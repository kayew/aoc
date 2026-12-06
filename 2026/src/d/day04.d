import std.stdio : writefln;
import std.file : slurp;
import std.algorithm : map, sum;
import std.array : array, join;

size_t min_instructions(const char[] barcode)
{
    auto maxlen = barcode.length;

    outer: foreach (length; 1 .. maxlen)
    {
        foreach (slot; 0 .. length)
        {
            char color = '?';

            for (auto j = slot; j < maxlen; j += length)
            {
                char c = barcode[j];

                if (c == '?')
                    continue;

                if (color == '?')
                    color = c;
                else if (c != color)
                    continue outer;
            }
        }

        return length;
    }

    return maxlen;
}

size_t part1(const string[] inp)
{
    return inp.map!(barcode => min_instructions(barcode)).array.sum;
}

size_t part2(const string[] inp)
{
    return min_instructions(inp.join);
}

void main(string[] args)
{
    auto inp = slurp!string(filename, "%s");
    writefln("Part 1: %d", part1(inp));
    writefln("Part 2: %d", part2(inp));
}
