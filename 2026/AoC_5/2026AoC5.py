import os
import re

import numpy as np

year = 2026
day = 5
filepath = os.path.join(os.getcwd(), f"{year}AoC{day}_sample.txt")
# filepath = os.path.join(os.getcwd(), f"{year}AoC{day}_input.txt")

buttons = open(filepath, "r").read().replace("\n", "").split(" ")


def op(ops, max_digi_4=False):
    timer = 0
    for k in ops:
        past = timer
        match k[1]:
            case "/":
                timer = timer // int(k[2])
            case "*":
                timer *= int(k[2])
            case "o":
                timer = int(format(timer, "o"))
            case "b":
                timer = int(str(timer)[:-1]) if timer > 10 else 0
            case _:
                if k[2] == "-":
                    timer = int(str(timer).replace(k[1], k[4]))
                else:
                    timer = int(str(timer) + k[1])
        if max_digi_4 and timer > 9999:
            timer = past
    return timer


def part2(buttons, possible, n):
    for i in range(n, 0, -1):
        timer = 0
        repeat = False
        for k in [buttons[int(c) - (10 - len(buttons))] for c in str(i)]:
            past = timer
            match k[1]:
                case "/":
                    timer = timer // int(k[2])
                case "*":
                    timer *= int(k[2])
                case "o":
                    timer = int(format(timer, "o"))
                case "b":
                    timer = int(str(timer)[:-1]) if timer > 10 else 0
                case _:
                    if k[2] == "-":
                        timer = int(str(timer).replace(k[1], k[4]))
                    else:
                        timer = int(str(timer) + k[1])
            if timer > 9999:
                timer = past
            if timer in possible:
                if repeat is True:
                    break
                repeat = True
            else:
                possible.append(timer)

    return possible


possible = []

for x in buttons:
    for y in buttons:
        for z in buttons:
            possible.append(op([x, y, z]))

# poss2 = part2(buttons, list(set(possible)), 10000000)
poss2 = part2(buttons, [], 10000000)

p1 = sum(set(possible))
p2 = sum(set(poss2))

print("p1 =", p1, "p2 =", p2)

