import std.stdio;
import std.conv : to;
import std.algorithm : canFind, sum, cartesianProduct, map;
import std.array : split, array;
import std.file : slurp;

enum MAX_DISPLAY = 9999;

enum Operation
{
    append,
    mult,
    div,
    replace,
    oct,
    bksp
}

struct Instruction
{
    Operation op;
    int a;
    int b;
}

Instruction compile(string instr)
{
    instr = instr[1 .. $ - 1];
    if (instr == "oct")
        return Instruction(Operation.oct);
    if (instr == "bksp")
        return Instruction(Operation.bksp);
    if (instr[0] == '*')
        return Instruction(Operation.mult, instr[1 .. $].to!int);
    if (instr[0] == '/')
        return Instruction(Operation.div, instr[1 .. $].to!int);
    if (instr.canFind("->"))
    {
        auto parts = instr.split("->");

        return Instruction(
            Operation.replace,
            parts[0].to!int,
            parts[1].to!int
        );
    }
    return Instruction(Operation.append, instr.to!int);
}

int replace_digits(int n, int from, int to)
{
    int result = 0;
    int place = 1;

    do
    {
        int digit = n % 10;

        result += (digit == from ? to : digit) * place;

        place *= 10;
        n /= 10;
    }
    while (n > 0);

    return result;
}

int octal(int n)
{
    int result = 0;
    int place = 1;

    while (n > 0)
    {
        result += (n % 8) * place;
        place *= 10;
        n /= 8;
    }

    return result;
}

int apply(int current, Instruction instr)
{
    int result;

    final switch (instr.op)
    {
    case Operation.append:
        result = current * 10 + instr.a;
        break;

    case Operation.mult:
        result = current * instr.a;
        break;

    case Operation.div:
        result = current / instr.a;
        break;

    case Operation.replace:
        result = replace_digits(current, instr.a, instr.b);
        break;

    case Operation.oct:
        result = octal(current);
        break;

    case Operation.bksp:
        result = current / 10;
        break;
    }

    return result > MAX_DISPLAY ? current : result;
}

int part1(const Instruction[] instr)
{
    bool[10_000] reachable;
    int total = 0;

    foreach (buttons; cartesianProduct(instr, instr, instr))
    {
        int current = 0;

        foreach (button; buttons)
            current = apply(current, button);

        if (!reachable[current])
        {
            reachable[current] = true;
            total += current;
        }
    }

    return total;
}

long part2(const Instruction[] instructions)
{
    bool[10_000] visited;
    int[10_000] queue;

    size_t head = 0;
    size_t tail = 1;

    visited[0] = true;
    queue[0] = 0;

    long total = 0;

    while (head < tail)
    {
        int current = queue[head++];

        foreach (instr; instructions)
        {
            int next = apply(current, instr);

            if (visited[next])
                continue;

            visited[next] = true;
            queue[tail++] = next;
            total += next;
        }
    }

    return total;
}

void main(string[] args)
{
    auto inp = slurp!string(args[1], "%s")[0].split.map!compile.array;
    writefln("Part 1: %d", inp.part1);
    writefln("Part 2: %d", inp.part2);
}
