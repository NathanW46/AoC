import os
import re
from collections import deque

import numpy as np

year = 2026
day = 6
# filepath = os.path.join(os.getcwd(), f"{year}AoC{day}_sample.txt")
# adj = np.zeros(shape=(9, 9))
filepath = os.path.join(os.getcwd(), f"{year}AoC{day}_input.txt")
adj = np.zeros(shape=(1681, 1681))

# create adjacency matrix
# print(adj, adj.shape)
test = []
with open(filepath, "r") as f:
    for l in f:
        a, b = l.strip("\n").split("-")
        c = b.split(",")
        test.append(int(a))
        for val in c:
            test.append(int(val))
            if int(val) == 2026:
                val = 1681
            if int(a) == 2026:
                a = 1681
            adj[int(a) - 1, int(val) - 1] = 1
            adj[int(val) - 1, int(a) - 1] = 1


# for i, x in enumerate(np.sort(list(set(test)))):
#     if i + 1 != x:
#         print(i, x)


def bfs(A, s):
    # A = adj matrix, s = starting index
    d = [-1] * len(A)  # track distance, -1 means unvisited
    q = deque([s])  # add starting index to queue
    d[s] = 0  # start at s

    while q:
        x = q.popleft()  # visit x
        for i in range(len(A[x])):  # for each column
            if A[x, i] == 1 and d[i] < 0:  # if connected and not visited
                d[i] = d[x] + 1  # visit i, add distance from last
                q.append(i)  # add i as a new starting point
    return d


deg = np.sum(adj, axis=1)
N = int(np.sqrt(np.nonzero(deg)[0].shape[0]))
graph = np.zeros(shape=(N, N))

# reconstruct graph
# corners
c = np.flatnonzero(deg == 2)
c1 = c[0]

# find distance to every node
d1 = bfs(adj, c1)
# new corner with same side
c2 = c[np.argsort([d1[x] for x in c[1:]])[0] + 1]
# distance to every node
d2 = bfs(adj, c2)
# reconstruct graph based on distance to corners
for i in range(len(d1)):
    a, b = d1[i], d2[i]
    graph[(b - a + N - 1) // 2, (a + b - N + 1) // 2] = i + 1

# with np.printoptions(threshold=np.inf):
#     print(adj)
#     print(deg)
#     print(d1, d2)
#     print(graph)


p1 = graph[N // 2, N // 2]


def align(graph, target):
    for flipped in (graph, np.fliplr(graph)):
        # rotate
        for k in range(4):
            g = np.rot90(flipped, k)  # try
            offsets = set()  # unique list of offsets
            for id, (x, y) in known.items():
                row, col = np.argwhere(g == id)[0]
                offsets.add((x - col, y - row))
            if len(offsets) == 1:  # check
                x0, y0 = offsets.pop()
                return g, int(x0), int(y0)


known = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

g, x0, y0 = align(graph, known)

x, y = np.where(g == 1681)
p2 = [y + x0, x + y0]
print("p1 =", p1, " p2 =", p2)

