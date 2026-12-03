import os
import re

import numpy as np

year = 2026
day = 3
# filepath = os.path.join(os.getcwd(), f"{year}AoC{day}_sample.txt")
filepath = os.path.join(os.getcwd(), f"{year}AoC{day}_input.txt")

grid = open(filepath, "r").read().splitlines()
p1 = 0


for i in range(len(grid)):
    for j in range(len(grid[0])):
        if grid[i][j] == "#":
            for k in range(j + 1, len(grid[0])):
                if grid[i][k] == "#":
                    p1 += (i + k - j) < len(grid) and (
                        grid[i + k - j][j] == grid[i + k - j][k] == "#"
                    )

p2 = 0

for i in range(len(grid)):
    for j in range(len(grid[0])):
        if grid[i][j] == "#":
            for k in range(j + 1, len(grid[0])):
                for m in range(i, len(grid)):
                    if grid[m][k] == "#":
                        p2 += (
                            (m + k - j) < len(grid)
                            and (j - m + i) >= 0
                            and (grid[i + k - j][j - m + i] == grid[m + k - j][k - m + i] == "#")
                        )

print("p1 =", p1, " p2 =", p2)
