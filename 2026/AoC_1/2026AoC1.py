import os
import re

import numpy as np

year = 2026
day = 1
# filepath = os.path.join(os.getcwd(), f"{year}AoC{day}_sample.txt")
filepath = os.path.join(os.getcwd(), f"{year}AoC{day}_input.txt")

ids = open(filepath, "r").read().splitlines()

unique = []
n = []

for id in ids:
    if id in unique:
        n[unique.index(id)] += 1
    else:
        unique.append(id)
        n.append(1)

# print(n, unique)

# sort
for j in range(len(n)):
    for i in range(j, 0, -1):
        if n[i] > n[i - 1]:
            n[i - 1], n[i] = n[i], n[i - 1]
            unique[i - 1], unique[i] = unique[i], unique[i - 1]

# print(n, unique)
part1 = int(unique[0]) * int(unique[1]) * int(unique[2])
part2 = int(unique[-1]) * int(unique[-2]) * int(unique[-3])
print("part1 =", part1, "part2 =", part2)
