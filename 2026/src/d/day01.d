import std.stdio;
import std.algorithm;
import std.array;
import std.file : slurp;
import std.typecons : tuple, Tuple;
import std.bigint;

Tuple!(int, int)[] read_inp(string filename)
{
    auto inp = slurp!int(filename, "%d");
    int[int] count;
    foreach (n; inp)
    {
        count[n]++;
    }

    return count.byKeyValue
        .map!(p => tuple(p.key, p.value))
        .array
        .sort!((a, b) => a[1] > b[1])
        .release;
}

void main(string[] args)
{
    auto inp = read_inp(args[1]);
    BigInt p1 = inp[0 .. 3]
        .map!(p => p[0])
        .array
        .fold!((a, b) => a * b)(BigInt(1));
    BigInt p2 = inp[$ - 3 .. $]
        .map!(p => p[0])
        .array
        .fold!((a, b) => a * b)(BigInt(1));

    writefln("Part 1: %d\nPart 2: %d", p1, p2);
}
