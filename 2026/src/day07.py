from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from functools import cache
from sys import argv
from typing import Literal

from sympy import SparseMatrix, zeros


@dataclass(frozen=True, slots=True)
class Point:
    x: int
    y: int

    def __add__(self, other: Point) -> Point:
        return Point(self.x + other.x, self.y + other.y)

    def midpoint(self, other: Point) -> Point:
        dx = (self.x + other.x) // 2
        dy = (self.y + other.y) // 2
        return Point(dx, dy)

    def __str__(self) -> str:
        return f"({self.x},{self.y})"

    def __repr__(self) -> str:
        return f"({self.x},{self.y})"


type Absolute = tuple[Literal["at"], Point]
type Relative = tuple[Literal["from"], Point, str]
type Between = tuple[Literal["between"], str, str]
type Location = Absolute | Relative | Between


def to_point(p: str) -> Point:
    return Point(*map(int, p.split(",")))


with open(argv[1], "r") as file:
    locations: dict[str, list[Location]] = defaultdict(list)

    for line in file.read().splitlines():
        if "is at" in line:
            p, val = line.split(" is at ")
            locations[p].append(("at", to_point(val)))
        if "from" in line:
            p1, rest = line.split(" is ")
            val, p2 = rest.split(" from ")
            locations[p1].append(("from", to_point(val), p2))
        if "between" in line:
            p1, rest = line.split(" is between ")
            p2, p3 = rest.split(" and ")
            locations[p1].append(("between", p2, p3))


resolved: dict[str, Point] = {}
visiting: set[str] = set()


@cache
def resolve(name: str) -> Point | None:
    if name in resolved:
        return resolved[name]

    if name in visiting:
        return None

    visiting.add(name)

    try:
        for instruction in locations.get(name, []):
            match instruction:
                case ("at", point):
                    result = point

                case ("from", offset, ref):
                    p = resolve(ref)

                    if p is None:
                        continue

                    result = p + offset

                case ("between", a, b):
                    pa, pb = resolve(a), resolve(b)

                    if pa is None or pb is None:
                        continue

                    result = pa.midpoint(pb)

                case _:
                    continue

            resolved[name] = result
            return result

        return None

    finally:
        visiting.remove(name)


def part1() -> Point:
    if (result := resolve("SHOVEL")) is None:
        raise ValueError("Unable to resolve SHOVEL")
    return result


def part2() -> Point:

    referenced: set[str] = set()

    for instructions in locations.values():
        for instruction in instructions:
            match instruction:
                case ("from", _, ref):
                    referenced.add(ref)

                case ("between", a, b):
                    referenced.update((a, b))

    names = sorted(locations.keys() | referenced)
    indices = {name: i for i, name in enumerate(names)}

    m = sum(map(len, locations.values()))
    n = len(names)

    M = SparseMatrix(m, n, {})
    R = zeros(m, 2)

    i = 0

    for name, instructions in locations.items():
        j = indices[name]

        for instruction in instructions:
            match instruction:
                case ("at", point):
                    M[i, j] += 1
                    R[i, 0] = point.x
                    R[i, 1] = point.y

                case ("from", offset, ref):
                    M[i, j] += 1
                    M[i, indices[ref]] -= 1
                    R[i, 0] = offset.x
                    R[i, 1] = offset.y

                case ("between", a, b):
                    M[i, j] += 2
                    M[i, indices[a]] -= 1
                    M[i, indices[b]] -= 1

            i += 1

    solution, _ = M.gauss_jordan_solve(R)

    x, y = solution.row(indices["X"])

    if x.free_symbols or y.free_symbols:
        raise ValueError("X is not uniquely determined:", x, y)

    return Point(x, y)


print(f"Part 1: {part1()}")
print(f"Part 2: {part2()}")
