from collections import Counter
from math import prod
from sys import argv

with open(argv[1], "r") as file:
    inp = Counter([int(x) for x in file]).most_common()

pt1 = prod([key for key, _ in inp[:3]])
pt2 = prod([key for key, _ in inp[-3:]])
print(f"Part 1: {pt1}\nPart 2: {pt2}")
