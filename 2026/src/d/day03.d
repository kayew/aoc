import std.stdio;
import std.file : slurp;
import std.typecons : tuple, Tuple;
import std.range : assumeSorted;
import std.math : abs;
import std.algorithm : sort, canFind;

alias Point = Tuple!(int, int);

Point[] read_inp(const string filename)
{
    Point[] trees;
    auto inp = slurp!string(filename, "%s");
    foreach (y, row; inp)
        foreach (x, col; row)
            if (col == '#')
                trees ~= tuple(cast(int) x, cast(int) y);
    return trees.sort.release;
}

int part1(const Point[] points)
{
    int squares = 0;
    auto lookup = points.assumeSorted;

    foreach (i, a; points)
    {
        foreach (b; points[i + 1 .. $])
        {
            if (a[1] == b[1])
            {
                auto dist = b[0] - a[0];
                auto c = tuple(a[0], a[1] + dist);
                auto d = tuple(b[0], b[1] + dist);

                if (lookup.contains(c) && lookup.contains(d))
                {
                    squares++;
                }
            }
        }
    }
    return squares;
}

int part2(const Point[] points)
{
    int squares = 0;
    auto lookup = points.assumeSorted;

    foreach (i, a; points)
    {
        foreach (b; points[i + 1 .. $])
        {
            int dx = b[0] - a[0];
            int dy = b[1] - a[1];

            auto c = tuple(a[0] + dy, a[1] - dx);
            auto d = tuple(b[0] + dy, b[1] - dx);

            if (lookup.contains(c) && lookup.contains(d))
            {
                squares++;
            }
        }
    }
    return squares / 2;
}

void main(string[] args)
{
    auto inp = read_inp(args[1]);
    writefln("Part 1: %d", part1(inp));
    writefln("Part 2: %d", part2(inp));
}
