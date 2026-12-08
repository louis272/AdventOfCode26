import math
from collections import deque

# Part 1
def part1():
    filename = "input.txt"

    # Save the input graph as adjacency list
    grid = {}
    with open(filename) as f:
        for line in f:
            lamp, conn_lamps = line.strip().split('-')
            for l in conn_lamps.split(','):
                grid.setdefault(lamp, set()).add(l)
                grid.setdefault(l, set()).add(lamp)

    # Count the number of edges out of a node
    # A lamp in a corner should have 2
    corners = []
    for (lamp, egdes) in grid.items():
        if len(egdes) == 2:
            corners.append(lamp)

    # Compute the distance matrix of the grid
    def distance_matrix():
        lamps = sorted(grid)
        n = len(lamps)
        idx = {lamp: i for i, lamp in enumerate(lamps)}
        D = []
        for lamp in lamps:
            row = [999999] * n
            row[idx[lamp]] = 0
            q = [lamp]
            while q:
                u = q.pop(0)
                for v in grid[u]:
                    if row[idx[v]] == 999999:
                        row[idx[v]] = row[idx[u]] + 1
                        q.append(v)
            D.append(row)
        return lamps, D

    lamps, D = distance_matrix()

    # Compute the eccentricity of all lamps
    ecc = {}
    for i, lamp in enumerate(lamps):
        ecc[lamp] = max(D[i])

    # The radius of the graph
    radius = min(ecc.values())

    # The center lamp is the one for which ecc[lamp] = radius
    center = [l for l, e in ecc.items() if e == radius]

    print(center)

part1()


# Part 2
def part2():
    filename = "input.txt"

    # Save the input graph as adjacency list
    graph = {}
    with open(filename) as f:
        for line in f:
            lamp, conn_lamps = line.strip().split('-')
            for l in conn_lamps.split(','):
                graph.setdefault(lamp, set()).add(l)
                graph.setdefault(l, set()).add(lamp)

    # Count the number of edges out of a node
    # A lamp in a corner should have 2
    corners = []
    for (lamp, egdes) in graph.items():
        if len(egdes) == 2:
            corners.append(lamp)

    # Construct the actual grid
    n = int(math.sqrt(len(graph)))
    grid = [[0]*n for _ in range(n)]
    
    # For a lamp l, the distances to the two corners are:
    # d0 = y + x
    # d1 = y + (n-1-x)
    # Sloving the system gives:
    # y = (d0 + d1 - n + 1) / 2
    # x = (d0 - d1 + n - 1) / 2

    def bfs(graph, start):
        dist = {start: 0}
        q = deque([start])
        while q:
            u = q.popleft()
            for v in graph[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1
                    q.append(v)
        return dist

    dist0 = bfs(graph, corners[0])  # Take the first corner (random)

    c1 = next(c for c in corners if c != corners[0] and dist0[c] == n - 1)  # Take not the opposite corner
    dist1 = bfs(graph, c1)

    for lamp in graph:
        d0, d1 = dist0[lamp], dist1[lamp]
        y = (d0 + d1 - n + 1) // 2
        x = (d0 - d1 + n - 1) // 2
        grid[y][x] = lamp

    # Positions of all lamps in the grid
    pos = {lamp: (x, y) for y, row in enumerate(grid) for x, lamp in enumerate(row)}

    # Known coordinates of some lamps
    coords = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}
    target = '2026'

    # The grid can be transformed without changing the underlying graph
    # All possible transforms of (x, y)
    transforms = [
        lambda x, y: (x, y),
        lambda x, y: (-x, y),
        lambda x, y: (x, -y),
        lambda x, y: (-x, -y),
        lambda x, y: (y, x),
        lambda x, y: (-y, x),
        lambda x, y: (y, -x),
        lambda x, y: (-y, -x),
    ]

    refs = list(coords)
    xg1, yg1 = pos[refs[0]]
    xc1, yc1 = coords[refs[0]]

    for T in transforms:
        # Match first known lamp
        tx, ty = T(xg1, yg1)
        x, y = xc1 - tx, yc1 - ty

        # Check the transform is possible
        possible = True
        for l in refs[1:]:
            xg, yg = pos[l]
            tx, ty = T(xg, yg)
            if (tx + x, ty + y) != coords[l]:
                possible = False
                break

        if possible:
            xg, yg = pos[target]
            tx, ty = T(xg, yg)
            res = (tx + x, ty + y)
            print(f"lamp {target} at coords: {res}")

part2()

