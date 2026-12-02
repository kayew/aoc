from sys import argv


class Dial:
    pos: int = 50
    land_zero: int = 0
    pass_zero: int = 0

    def l(self, dist: int) -> None:
        for _ in range(dist):
            self.pos = self.pos - 1
            self.pos %= 100
            self.check_pass_zero()
        self.check_land_zero()

    def r(self, dist: int) -> None:
        for _ in range(dist):
            self.pos = self.pos + 1
            self.pos %= 100
            self.check_pass_zero()
        self.check_land_zero()

    def check_pass_zero(self) -> None:
        if self.pos == 0:
            self.pass_zero += 1

    def check_land_zero(self) -> None:
        if self.pos == 0:
            self.land_zero += 1

    def get_part1(self) -> int:
        return self.land_zero

    def get_part2(self) -> int:
        return self.pass_zero


if __name__ == "__main__":
    with open(argv[1], "r") as file:
        inst = file.read().splitlines()
    d = Dial()
    for i in inst:
        dir, dist = i[0], int(i[1:])
        if dir == "L":
            d.l(dist)
        else:
            d.r(dist)
    print(f"Part 1: {d.get_part1()}\nPart 2: {d.get_part2()}")
