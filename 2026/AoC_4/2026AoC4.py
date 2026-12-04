import os
import re

import numpy as np

year = 2026
day = 4
# filepath = os.path.join(os.getcwd(), f"{year}AoC{day}_sample.txt")
filepath = os.path.join(os.getcwd(), f"{year}AoC{day}_input.txt")


codes = open(filepath, "r").read().splitlines()


p1 = 0

for c in codes:
    for i in range(1, len(c) + 1):
        check = []
        for j in range(i):
            check.append(len(set(c[j::i]) - {"?"}) <= 1)
        if all(check):
            p1 += i
            break

c = open(filepath, "r").read().replace("\n", "")
p2 = 0
for i in range(1, len(c) + 1):
    check = []
    for j in range(i):
        check.append(len(set(c[j::i]) - {"?"}) <= 1)
    if all(check):
        p2 += i
        break

print("p1 =", p1, " p2 =", p2)

