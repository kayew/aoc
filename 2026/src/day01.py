from collections import Counter
from math import prod

with open("inp/ex01.txt", "r") as file:
    inp = Counter([int(x) for x in file]).most_common()

pt1 = prod([key for key, _ in inp[:3]])
pt2 = prod([key for key, _ in inp[:-4:-1]])
print(f"Part 1: {pt1}\nPart 2: {pt2}")
