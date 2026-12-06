import std.stdio;
import std.file : slurp;
import std.array;
import std.bigint;

char[] read_inp(const string filename)
{
    char[] inp = slurp!string(filename, "%s")[0].dup;
    return inp;
}

int distance(const int current, const int target)
{
    return (target - current + 5) % 6 + 1;
}

BigInt part1(const char[] inp, const int[char] pos)
{
    int current = 0;
    BigInt total = 0;

    foreach (point; inp)
    {
        int target = pos[point];
        int dist = distance(current, target);
        total += dist;
        current = target;
    }

    return total;
}

BigInt part2(const char[] inp, const int[char] pos)
{
    int current = 0;
    BigInt total = 0;
    int[char] count;
    foreach (color; inp)
    {
        count[color]++;
    }

    foreach (color; "rvbgyo")
    {
        if (int c = count.get(color, 0))
        {
            int target = pos[color];
            total += distance(current, target) + 6 * (c - 1);
            current = target;
        }
    }

    return total;
}

void main(string[] args)
{
    int[char] pos;
    foreach (i, color; "roygbv")
    {
        pos[color] = cast(int) i;
    }

    char[] inp = read_inp(args[1]);
    writefln("Part 1: %d\nPart 2: %d", part1(inp, pos), part2(inp, pos));
}
