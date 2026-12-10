from collections import deque
from copy import deepcopy
from sys import argv

with open(argv[1], "r") as file:
    grid = [list(x.strip()) for x in file]

ROWS = len(grid)
COLS = len(grid[0])
TOTAL_TRACES = sum(tile != "#" for row in grid for tile in row)

DIR_CONN = {
    "|": {(-1, 0), (1, 0)},
    "-": {(0, 1), (0, -1)},
    "F": {(0, 1), (1, 0)},
    "7": {(1, 0), (0, -1)},
    "L": {(-1, 0), (0, 1)},
    "J": {(-1, 0), (0, -1)},
}

DIRECTIONS = {(-1, 0), (1, 0), (0, 1), (0, -1)}

PRINT_TIME = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def get_candidates(grid, row, col) -> list[str]:
    required = set()
    prohibited = set()

    for dr, dc in DIRECTIONS:
        nr = row + dr
        nc = col + dc

        if not (0 <= nr < ROWS) or not (0 <= nc < COLS):
            prohibited.add((dr, dc))
            continue

        neighbor = grid[nr][nc]

        if neighbor == "#":
            prohibited.add((dr, dc))
        elif neighbor == ".":
            continue
        elif (-dr, -dc) in DIR_CONN[neighbor]:
            required.add((dr, dc))
        else:
            prohibited.add((dr, dc))

    return [
        trace
        for trace, conns in DIR_CONN.items()
        if required.issubset(conns) and prohibited.isdisjoint(conns)
    ]


def print_time(r, c, trace) -> int:
    return (1 + r + c * 1000) * PRINT_TIME.get(trace, 0)


def propagate(grid) -> bool:
    queue = deque((r, c) for r in range(ROWS) for c in range(COLS) if grid[r][c] == ".")

    while queue:
        r, c = queue.popleft()

        if grid[r][c] != ".":
            continue

        if not (candidates := get_candidates(grid, r, c)):
            return False

        if len(candidates) != 1:
            continue

        grid[r][c] = candidates[0]

        for dr, dc in DIRECTIONS:
            nr = r + dr
            nc = c + dc

            if (0 <= nr < ROWS and 0 <= nc < COLS) and (grid[nr][nc] == "."):
                queue.append((nr, nc))

    return True


def follow_circuit(grid, row, col) -> tuple[set[tuple[int, int]], str]:
    visited = set()
    incoming_conn = set()
    start = (row, col)
    while (row, col) not in visited:
        if not (0 <= row < ROWS and 0 <= col < COLS):
            return visited, "invalid"

        tile = grid[row][col]

        if tile == ".":
            return visited, "incomplete"
        if tile == "#":
            return visited, "invalid"

        if tile in DIR_CONN:
            visited.add((row, col))
            conn = DIR_CONN[tile]

            if not incoming_conn.issubset(conn):
                return visited, "invalid"

            dr, dc = next(iter(conn - incoming_conn))

            row += dr
            col += dc
            incoming_conn = {(-dr, -dc)}

    if start != (row, col) or not incoming_conn.issubset(DIR_CONN[grid[row][col]]):
        return visited, "invalid"

    if len(visited) == TOTAL_TRACES:
        return visited, "complete"

    return visited, "premature"


def check_board(grid) -> bool:
    checked = set()
    for r in range(ROWS):
        for c in range(COLS):
            tile = grid[r][c]
            if (r, c) in checked or tile not in DIR_CONN:
                continue

            visited, status = follow_circuit(grid, r, c)
            checked.update(visited)
            if status in ["invalid", "premature"]:
                return False
    return True


def solve(grid):
    if not propagate(grid):
        return None

    if not check_board(grid):
        return None

    if not any("." in row for row in grid):
        return grid

    r, c, candidates = min(
        (
            (r, c, get_candidates(grid, r, c))
            for r in range(ROWS)
            for c in range(COLS)
            if grid[r][c] == "."
        ),
        key=lambda x: len(x[2]),
    )

    for candidate in candidates:
        new_grid = deepcopy(grid)
        new_grid[r][c] = candidate

        if (result := solve(new_grid)) is not None:
            return result

    return None


def score(grid) -> int:
    return sum(print_time(r, c, grid[r][c]) for r in range(ROWS) for c in range(COLS))


def part1(grid) -> int:
    if not propagate(grid):
        raise ValueError("Contradiction detected")
    return score(grid)


def part2(grid) -> int:
    if (result := solve(grid)) is None:
        raise ValueError("Solve failed")

    return score(result)


print(f"Part 1: {part1(grid)}")
print(f"Part 2: {part2(grid)}")
