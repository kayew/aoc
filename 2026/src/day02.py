from collections import Counter
from sys import argv

with open(argv[1], "r") as file:
    inp = [y for x in file for y in x.strip()]

cycle = "roygbv"
pos = {color: i for i, color in enumerate(cycle)}


def part1() -> int:
    current = 0
    total = 0

    for point in inp:
        target = pos[point]
        dist = (target - current - 1) % 6 + 1
        total += dist
        current = target
    return total


def part2() -> int:
    total = 0
    current = 0
    count = Counter(inp)

    for color in "rvbgyo":
        if c := count[color]:
            target = pos[color]
            total += ((target - current) % 6 or 6) + (6 * (c - 1))
            current = target

    return total


print(f"Part 1: {part1()}\nPart 2: {part2()}")
