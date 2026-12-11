from collections import deque
from dataclasses import dataclass, field
from heapq import heappop, heappush
from math import prod
from sys import argv

DIRECTIONS = {
    "U": (-1, 0),
    "L": (0, -1),
    "D": (1, 0),
    "R": (0, 1),
}

type Point = tuple[int, int]
type State = tuple[Point, ...]


@dataclass
class Region:
    robots: set[Point]
    shelters: set[Point]
    walkable: set[Point]
    distances: dict[Point, int] = field(default_factory=dict)

    @property
    def distance(self) -> int:
        assert len(self.robots) == len(self.shelters) == 1
        return self.distances[next(iter(self.robots))]


def define_region(r) -> Region:
    robots = set()
    shelters = set()
    walkable = set()

    for x, row in enumerate(r):
        for y, tile in enumerate(row):
            if tile != "#":
                walkable.add((x, y))

            match tile:
                case "@":
                    robots.add((x, y))
                case "S":
                    shelters.add((x, y))

    return Region(robots, shelters, walkable)


def bfs(graph, start):
    queue = deque([start])
    dist = {start: 0}

    while queue:
        x, y = current = queue.popleft()

        for dx, dy in DIRECTIONS.values():
            neighbor = (x + dx, y + dy)

            if neighbor in graph and neighbor not in dist:
                dist[neighbor] = dist[current] + 1
                queue.append(neighbor)

    return dist


def split_region(r: Region) -> list[Region]:
    subregions = []
    visited = set()

    for shelter in r.shelters:
        if shelter in visited:
            continue

        dist = bfs(r.walkable, shelter)
        comp = set(dist)

        subregions.append(
            Region(
                r.robots & comp,
                r.shelters & comp,
                comp,
                dist,
            )
        )

        visited |= comp

    return subregions


def broadcast_astar(region: list[Region]) -> int:

    def heuristic(state: State, region: list[Region]) -> int:
        return max(sub.distances[pos] for pos, sub in zip(state, region))

    start = tuple(next(iter(sub.robots)) for sub in region)
    goal = tuple(next(iter(sub.shelters)) for sub in region)

    queue = [(heuristic(start, region), 0, start)]
    dist = {start: 0}

    while queue:
        _, cost, current = heappop(queue)

        if cost != dist[current]:
            continue

        if current == goal:
            return cost

        for direction in DIRECTIONS.values():
            neighbor = broadcast(current, region, direction)
            new_cost = cost + 1

            if new_cost < dist.get(neighbor, float("inf")):
                dist[neighbor] = new_cost

                priority = new_cost + heuristic(neighbor, region)

                heappush(queue, (priority, new_cost, neighbor))

    raise ValueError("No solution found")


def broadcast(state: State, region: list[Region], direction: Point) -> State:
    dx, dy = direction
    pos: list[Point] = []

    for (x, y), sub in zip(state, region):
        neighbor = (x + dx, y + dy)

        if neighbor in sub.walkable:
            pos.append(neighbor)
        else:
            pos.append((x, y))

    return tuple(pos)


with open(argv[1], "r") as file:
    regions = [define_region(r.splitlines()) for r in file.read().strip().split("\n\n")]
    subregions = [split_region(r) for r in regions]


def part1() -> int:
    return prod(sum(sub.distance for sub in region) for region in subregions)


def part2() -> int:
    return prod(broadcast_astar(region) for region in subregions)


print(f"Part 1: {part1()}")
print(f"Part 2: {part2()}")
