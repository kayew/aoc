from sys import argv

with open(argv[1], "r") as file:
    inp = file.read().splitlines()


def min_instructions(barcode: str) -> int:
    maxlen = len(barcode)

    for length in range(1, maxlen):
        for slot in range(length):
            color = "?"

            for j in range(slot, maxlen, length):
                c = barcode[j]

                if c == "?":
                    continue

                if color == "?":
                    color = c
                elif c != color:
                    break
            else:
                continue

            break
        else:
            return length

    return maxlen


def part1() -> int:
    return sum(min_instructions(barcode) for barcode in inp)


def part2() -> int:
    return min_instructions("".join(inp))


print(f"Part 1: {part1()}\nPart 2: {part2()}")
