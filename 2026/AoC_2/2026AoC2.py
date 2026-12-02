import os
import re

import numpy as np

year = 2026
day = 2
filepath = os.path.join(os.getcwd(), f"{year}AoC{day}_input.txt")

program = open(filepath, "r").read().splitlines()[0]

# program = "roygbvroygbvroygbv"
pattern = "roygbv"

part1 = pattern.index(program[0]) if program[0] != "r" else 6
for i in range(1, len(program)):
    # print(program[i], pattern.index(program[i]), pattern.index(program[i + 1]))
    step = (pattern.index(program[i]) - pattern.index(program[i - 1])) % 6
    part1 += step if step != 0 else 6

part2 = 6 * program.count("r")
for c in pattern[1:]:
    part2 += 5 + 6 * (program.count(c) - 1)


print("part1 =", part1, "part2 =", part2)

