from math import isqrt
from sys import argv

with open(argv[1], "r") as file:
    seed, start, length = (line.strip().split(": ")[1] for line in file)
    start: int = int(start)
    length: int = int(length)


def resolve(s, p):
    ls = len(s)
    while p > ls:
        N = (isqrt(8 * (p - ls) - 7) + 1) // 2
        p = ls + N * (N + 3) // 2 - p
        # k = p - (ls + (N * (N - 1)) // 2) - 1
        # p = 2 * N - 1 - k
    return s[p - 1]


def solve(seed, start, length):
    return "".join(resolve(seed, p) for p in range(start, start + length))


print(f"Part 1: {solve(seed, start, length)}")
print(f"Part 2: {solve(seed, start + 100_000_000_000_000, length)}")
