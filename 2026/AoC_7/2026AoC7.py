import os
import re

import numpy as np


def find_center(a, b):
    xa, ya, xb, yb = a[1], a[2], b[1], b[2]
    return [(xb + xa) // 2, (yb + ya) // 2]


def walk_from(k, x1, y1):
    _, x2, y2 = coords[keys.index(k)]
    # print(x1, x2, y1, y2)
    return [x2 + x1, y2 + y1]


def postorder(keys, coords, s):
    c1 = coords
    stack = [(s, False)]
    while stack:
        x, done = stack.pop()
        # print("Working Node: ", keys[x])
        if done:
            # print(coords[x])
            match c1[x][0]:
                case "b":
                    a, b = c1[keys.index(c1[x][1])], c1[keys.index(c1[x][2])]
                    # print(a, b)
                    c1[x] = ["a", *find_center(a, b)]
                case "f":
                    _m, x1, y1, k = c1[x]
                    c1[x] = ["a", *walk_from(k, x1, y1)]
        else:
            stack.append((x, True))  # come back to this node later
            match c1[x][0]:
                case "b":
                    if c1[x][2] not in keys:
                        print(c1[x][2], "not in keys")
                    if c1[x][1] not in keys:
                        print(c1[x][1], "not in keys")
                    a = keys.index(c1[x][1])
                    b = keys.index(c1[x][2])
                    stack.append((a, False))
                    stack.append((b, False))
                case "f":
                    if c1[x][3] not in keys:
                        print(c1[x][3], "not in keys")
                    stack.append((keys.index(c1[x][3]), False))
    return c1


def find(cs, k, keys):
    contains = []
    for i, c in enumerate(cs):
        if k in c:
            print((keys[i], c))
            contains.append((keys[i], c))

    for c in contains:
        if c[0] in keys:
            print(c)
    # for c in contains:
    #     if
    return ["f", 0, 0, "SHOVEL"]


year = 2026
day = 7
# filepath = os.path.join(os.getcwd(), f"{year}AoC{day}_sample.txt")
filepath = os.path.join(os.getcwd(), f"{year}AoC{day}_input.txt")

keys = []
coords = []

with open(filepath, "r") as f:
    for l in f:
        l = l.rstrip("\n").split(" ")
        keys.append(l[0])
        # print(l)
        if l[2] == "at":
            a, b = l[3].split(",")
            coords.append(["a", int(a), int(b)])
        elif l[2] == "between":
            coords.append(["b", l[3], l[5]])
        else:
            a, b = l[2].split(",")
            coords.append(["f", int(a), int(b), l[4]])


# for i in range(len(keys)):
#     print(keys[i], coords[i])

# get duplicates

s = keys.index("SHOVEL")
c1 = postorder(keys, coords, s)
_, p1x, p1y = coords[s]

same = {}
for c in coords:
    indices = [i for i, x in enumerate(coords) if set(x) == set(c)]
    if len(indices) > 1:
        # print(indices[0], indices[1])
        same[keys[indices[0]]] = keys[indices[1]]
        # for i in indices:
        #     if c1[indices[0]][0] == "a":
        #         print("here")

# get missing
missing = set()
for i, c in enumerate(coords):
    match c[0]:
        case "b":
            if c[1] not in keys:
                missing.add(keys[i])
            if c[2] not in keys:
                missing.add(keys[i])
        case "f":
            if c[3] not in keys:
                missing.add(keys[i])

# swap instructions of duplicate keys
for i, k in enumerate(keys):
    if k in missing and k in same:
        for j, c in enumerate(c1):
            keys[i] = same[k]
            if k in c:
                print(k)
                print(c, k)
                c1[j][c.index(k)] = same[k]

print(c1[keys.index("X")])
print(len(same))
print(same["DNNBJ"])
print(same[same["DNNBJ"]])

for i, c in enumerate(c1):
    match c[0]:
        case "b":
            if c[1] not in keys:
                keys.pop(i)
                c1.pop(i)
            if c[2] not in keys:
                c1.pop(i)
                keys.pop(i)
        case "f":
            if c[3] not in keys:
                c1.pop(i)
                keys.pop(i)

print(len(missing))
# print(coords[keys.index("SPWH")])

# match c[0]:
#     case "b":
#         if c[1] not in keys:
#             new_c = find(coords, c[1], keys)
#             keys.append(c[1])
#             coords.append(new_c)
#         if c[2] not in keys:
#             new_c = find(coords, c[2], keys)
#             keys.append(c[2])
#             coords.append(new_c)
#     case "f":
#         if c[3] not in keys:
#             new_c = find(coords, c[3], keys)
#             keys.append(c[3])
#             coords.append(new_c)


print("part2")
c2 = postorder(keys, c1, keys.index("X"))
_, p2x, p2y = c2[keys.index("X")]
print(f"p1 = {p1x},{p1y}")
print(f"p2 = {p2x},{p2y}")
