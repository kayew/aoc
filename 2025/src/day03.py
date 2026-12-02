from itertools import combinations
from sys import argv

with open(argv[1], "r") as file:
    inp = [[rating for rating in battery] for battery in file.read().splitlines()]


def part1() -> int:
    jolt_sum = 0
    for rating in inp:
        combo = combinations(rating, 2)
        jolt_sum += max([int(x + y) for x, y in combo])
    return jolt_sum


def part2() -> int:
    def max_joltage(rating, k) -> int:
        result = []
        start = 0
        for i in range(k):
            end = len(rating) - (k - i) + 1
            digit = max(rating[start:end])
            result.append(digit)
            start = rating.index(digit, start, end) + 1
        return int("".join(result))

    return sum(max_joltage(rating, 12) for rating in inp)


print(f"Part 1: {part1()}\nPart 2: {part2()}")
