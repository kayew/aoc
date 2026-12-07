import std.stdio : writefln;
import std.file : slurp;
import std.typecons : tuple, Tuple;
import std.range : front, empty;
import std.math : sqrt;
import std.algorithm : map, all, find;
import std.array : array, assocArray;

alias G = int[][int];
alias D = int[int];
alias Point = Tuple!(int, "x", int, "y");

auto CORNER_LEN = 0;

G read_inp(const string filename)
{
    G graph;
    foreach (row; slurp!(int, int[])(filename, "%d-%(%d,%)"))
    {
        auto vertex = row[0];
        foreach (neighbor; row[1])
        {
            graph.require(vertex) ~= neighbor;
            graph.require(neighbor) ~= vertex;
        }
    }
    CORNER_LEN = cast(int) sqrt(cast(double) graph.length) - 1;
    return graph;
}

int[] find_corners(const G graph)
{
    int[] corners = [];
    foreach (light, adj; graph)
        if (adj.length == 2)
            corners ~= light;
    return corners;
}

D bfs(const G graph, const int start)
{
    D dist = [start: 0];
    int[] queue = [start];

    while (queue.length)
    {
        auto current = queue[0];
        queue = queue[1 .. $];

        foreach (neighbor; graph[current])
        {
            if (neighbor !in dist)
            {
                dist[neighbor] = dist[current] + 1;
                queue ~= neighbor;
            }
        }
    }
    return dist;
}

Point local_coord(const int vertex, const D dist_a, const D dist_b)
{
    auto da = dist_a[vertex];
    auto db = dist_b[vertex];

    int x = (da - db + CORNER_LEN) / 2;
    int y = (da + db - CORNER_LEN) / 2;

    return Point(x, y);
}

int part1(const G graph, const int[] corners)
{
    D[] corner_dist = corners
        .map!(c => bfs(graph, c))
        .array;

    foreach (vertex; graph.byKey)
    {
        auto dist = corner_dist[0][vertex];

        if (corner_dist.all!(d => d[vertex] == dist))
            return vertex;
    }

    return -1;
}

Point[8] transform(int x, int y)
{
    return [
        Point(x, y),
        Point(CORNER_LEN - y, x),
        Point(CORNER_LEN - x, CORNER_LEN - y),
        Point(y, CORNER_LEN - x),
        Point(CORNER_LEN - x, y),
        Point(x, CORNER_LEN - y),
        Point(y, x),
        Point(CORNER_LEN - y, CORNER_LEN - x)
    ];
}

Point part2(const G graph, const int[] corners)
{
    auto a = corners[0];
    D dist_a = bfs(graph, a);

    auto b = corners[].find!(c => dist_a[c] == CORNER_LEN).front;
    D dist_b = bfs(graph, b);

    auto coords = [Point(47, 30), Point(29, 59), Point(56, 35)];

    Point[int] local;

    foreach (vertex; [1, 2, 3, 2026])
        local[vertex] = local_coord(vertex, dist_a, dist_b);

    Point[8][int] local_c = local.byKeyValue
        .map!(p => tuple(p.key, transform(p.value.x, p.value.y)))
        .assocArray;

    foreach (i; 0 .. 8)
    {
        int x1 = local_c[1][i].x;
        int y1 = local_c[1][i].y;

        int dx = coords[0].x - x1;
        int dy = coords[0].y - y1;

        Point[int] translated;
        foreach (v, c; local_c)
            translated[v] = Point(c[i].x + dx, c[i].y + dy);

        if (translated[2] == coords[1] && translated[3] == coords[2])
            return translated[2026];
    }

    return Point(0, 0);
}

void main(string[] args)
{
    G graph = read_inp(args[1]);
    int[] corners = find_corners(graph);
    writefln("Part 1: %d", part1(graph, corners));
    Point p = part2(graph, corners);
    writefln("Part 2: %d,%d", p.x, p.y);
}
