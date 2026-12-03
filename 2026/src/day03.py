from itertools import combinations
from sys import argv

with open(argv[1], "r") as file:
    inp = [x.strip() for x in file]

tree_loc: set[tuple[int, int]] = {
    (x, y) for x, row in enumerate(inp) for y, cell in enumerate(row) if cell == "#"
}

trees = sorted(tree_loc)


def part1() -> int:
    squares = 0
    for (x1, y1), (x2, y2) in combinations(trees, 2):
        if y1 == y2:
            dist = abs(x2 - x1)
            c = (x1, y1 + dist)
            d = (x2, y2 + dist)
            if c in tree_loc and d in tree_loc:
                squares += 1
    return squares


def part2() -> int:
    squares = 0
    for (x1, y1), (x2, y2) in combinations(trees, 2):
        dx = x2 - x1
        dy = y2 - y1

        c = (x1 + dy, y1 - dx)
        d = (x2 + dy, y2 - dx)

        if c in tree_loc and d in tree_loc:
            squares += 1

    return squares // 2


print(f"Part 1: {part1()}\nPart 2: {part2()}")
