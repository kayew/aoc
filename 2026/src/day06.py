from collections import defaultdict, deque
from math import isqrt
from sys import argv

with open(argv[1], "r") as file:
    graph: dict[int, set[int]] = defaultdict(set)
    for line in file:
        light, conn = line.split("-")
        a = int(light)

        for b in map(int, conn.split(",")):
            graph[a].add(b)
            graph[b].add(a)
    corners = [light for light, adj in graph.items() if len(adj) == 2]
    corner_len = isqrt(len(graph)) - 1


def bfs(graph, start):
    queue = deque([start])
    dist = {start: 0}

    while queue:
        current = queue.popleft()

        for neighbor in graph[current]:
            if neighbor not in dist:
                dist[neighbor] = dist[current] + 1
                queue.append(neighbor)

    return dist


def local_coord(vertex, dist_a, dist_b):
    da = dist_a[vertex]
    db = dist_b[vertex]

    x = (da - db + corner_len) // 2
    y = (da + db - corner_len) // 2

    return (x, y)


def part1():
    corner_dist = [bfs(graph, corner) for corner in corners]
    for vertex in graph:
        vertex_dist = {d[vertex] for d in corner_dist}
        if len(vertex_dist) == 1:
            return vertex


def part2():
    a = corners[0]
    dist_a = bfs(graph, a)

    b = next(c for c in corners if dist_a[c] == corner_len)
    dist_b = bfs(graph, b)

    transforms = lambda x, y: [
        (x, y),
        (corner_len - y, x),
        (corner_len - x, corner_len - y),
        (y, corner_len - x),
        (corner_len - x, y),
        (x, corner_len - y),
        (y, x),
        (corner_len - y, corner_len - x),
    ]

    coords = [(47, 30), (29, 59), (56, 35)]
    local = {vertex: local_coord(vertex, dist_a, dist_b) for vertex in (1, 2, 3, 2026)}
    local_c = {k: transforms(*v) for k, v in local.items()}
    for i in range(8):
        x1, y1 = local_c[1][i]

        dx = coords[0][0] - x1
        dy = coords[0][1] - y1

        translated = {
            vertex: (c[i][0] + dx, c[i][1] + dy) for vertex, c in local_c.items()
        }

        if translated[2] == coords[1] and translated[3] == coords[2]:
            return translated[2026]


print(f"Part 1: {part1()}")
print(f"Part 2: {part2()}")
