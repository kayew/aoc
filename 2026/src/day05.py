from itertools import product
from sys import argv


class Microwave:
    def __init__(self):
        self.display: str = "0"

    def press(self, instr: str) -> None:
        match instr:
            case s if s.isdigit():
                self.append(s)
            case s if s[0] == "*":
                self.mult(s[1:])
            case s if s[0] == "/":
                self.div(s[1:])
            case s if "->" in s:
                o, n = s.split("->")
                self.replace(o, n)
            case "oct":
                self.oct()
            case "bksp":
                self.bksp()
            case _:
                raise ValueError(f"invalid instruction: {instr}")

    def press_multiple(self, instr: tuple[str, ...]) -> int:
        for i in instr:
            self.press(i)
        return int(self.display)

    def _update_display(self, value: str | int) -> None:
        new_value = str(value).lstrip("0") or "0"

        if len(new_value) <= 4:
            self.display = new_value

    def append(self, value: str) -> None:
        self._update_display(self.display + value)

    def mult(self, value: str) -> None:
        self._update_display(int(self.display) * int(value))

    def div(self, value: str) -> None:
        self._update_display(int(self.display) // int(value))

    def replace(self, old: str, new: str) -> None:
        self._update_display(self.display.replace(old, new))

    def oct(self) -> None:
        self._update_display(oct(int(self.display))[2:])

    def bksp(self) -> None:
        self._update_display(self.display[:-1])


with open(argv[1], "r") as file:
    inp = [x[1:-1] for x in file.read().split()]


def part1() -> int:
    possible: set[int] = set()
    for buttons in product(inp, repeat=3):
        possible.add(Microwave().press_multiple(buttons))
    return sum(possible)


def part2() -> int:
    possible: set[str] = {"0"}
    stack = ["0"]
    m = Microwave()

    while stack:
        current = stack.pop()

        for instr in inp:
            m.display = current
            m.press(instr)

            if m.display not in possible:
                possible.add(m.display)
                stack.append(m.display)

    return sum(map(int, possible))


print(f"Part 1: {part1()}\nPart 2: {part2()}")
