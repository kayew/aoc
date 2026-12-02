from sys import argv

with open(argv[1], "r") as file:
    inp = [
        (int(x), int(y))
        for part in file.read().split(",")
        for x, y in [part.split("-")]
    ]


def has_repeat_pt1(id: int) -> bool:
    num = str(id)
    mid = len(num) // 2
    return num[:mid] == num[mid:]


def has_repeat_pt2(id: int) -> bool:
    num = str(id)
    return num in (num + num)[1:-1]


def part1() -> int:
    sol: list[int] = []
    for id_range in inp:
        rmin, rmax = id_range
        for id in range(rmin, rmax + 1):
            if has_repeat_pt1(id):
                sol.append(id)
    return sum(sol)


def part2():
    sol: list[int] = []
    for id_range in inp:
        rmin, rmax = id_range
        for id in range(rmin, rmax + 1):
            if has_repeat_pt2(id):
                sol.append(id)
    return sum(sol)


print(f"Part 1: {part1()}\nPart 2: {part2()}")
