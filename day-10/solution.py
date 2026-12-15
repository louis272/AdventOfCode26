import math
from collections import deque

class Graph():
    def __init__(self, size):
        self.adj_matrix = [[0] * size for _ in range(size)]
        self.size = size
        self.vertex_data = [''] * size

    def add_edge(self, u, v, weight):
        if 0 <= u < self.size and 0 <= v < self.size:
            self.adj_matrix[u][v] = weight
            self.adj_matrix[v][u] = weight

    def add_vertex_data(self, vertex, data):
        if 0 <= vertex < self.size:
            self.vertex_data[vertex] = data

def dijkstra(graph: Graph, src):
    start_vertex = graph.vertex_data.index(src)
    distances = [float('inf')] * graph.size
    distances[start_vertex] = 0
    visited = [False] * graph.size

    for _ in range(graph.size):
        min_dist = float('inf')
        u = None
        for i in range(graph.size):
            if not visited[i] and distances[i] < min_dist:
                min_dist = distances[i]
                u = i

        if u is None:
            break

        visited[u] = True

        for v in range(graph.size):
            if graph.adj_matrix[u][v] != 0 and not visited[v]:
                alt = distances[u] + graph.adj_matrix[u][v]
                if alt < distances[v]:
                    distances[v] = alt

    return distances

# Part 1
def part1():
    filename = "input.txt"

    regions = []
    weight = 1
    robots = []
    shelters = []

    with open(filename) as f:
        grid = []
        grids = []
        for line in f:
            row = [char for char in line.strip()]
            if len(row) == 0:
                if grid:
                    grids.append(grid)
                    grid = []
            else:
                grid.append(row)
        if grid:
            grids.append(grid)
        
    for grid in grids:
        height = len(grid)
        width = len(grid[0])
        region = Graph(height * width)
        region_robots = []
        region_shelters = []
        for r in range(height):
            for c in range(width):
                if grid[r][c] != '#':
                    idx = r * width + c

                    if grid[r][c] == '@':
                        region_robots.append(idx)
                    elif grid[r][c] == 'S':
                        region_shelters.append(idx)

                    region.add_vertex_data(idx, idx)

                    if grid[r-1][c] != '#':
                        n_idx = idx-width
                        region.add_edge(idx, n_idx, weight)
                    if grid[r][c+1] != '#':
                        n_idx = idx+1
                        region.add_edge(idx, n_idx, weight)
                    if grid[r+1][c] != '#':
                        n_idx = idx+width
                        region.add_edge(idx, n_idx, weight)
                    if grid[r][c-1] != '#':
                        n_idx = idx-1
                        region.add_edge(idx, n_idx, weight)
        
        regions.append(region)
        robots.append(region_robots)
        shelters.append(region_shelters)

    nb_instructions = []
    for idx, region in enumerate(regions):
        nb_inst = []
        for robot in robots[idx]:
            distances = dijkstra(region, robot)

            nearest_shelter = None
            min_dist = math.inf
            
            for shelter in shelters[idx]:
                dist = distances[shelter]
                if math.isfinite(dist) and dist < min_dist:
                    min_dist = dist
                    nearest_shelter = shelter

            if nearest_shelter is not None:
                nb_inst.append(min_dist)
                print(f"Region {idx}, Robot {robot}: nearest shelter {nearest_shelter}")

        nb_instructions.append(sum(nb_inst))

    print(math.prod(nb_instructions))

part1()


# Part 2
# This solution is based on the assumption that each robot has its own path,
# that cannot be accessed by another one. (Maybe a bit cheaty, but it works
# for the given inputs.)
def part2_sloooow():
    filename = "input.txt"

    regions = []
    weight = 1
    robots = []
    shelters = []

    with open(filename) as f:
        grid = []
        grids = []
        for line in f:
            row = [char for char in line.strip()]
            if len(row) == 0:
                if grid:
                    grids.append(grid)
                    grid = []
            else:
                grid.append(row)
        if grid:
            grids.append(grid)

    widths = []
    heights = []
    for grid in grids:
        height = len(grid)
        width = len(grid[0])
        region = Graph(height * width)
        widths.append(width)
        heights.append(height)
        region_robots = []
        region_shelters = []
        for r in range(height):
            for c in range(width):
                if grid[r][c] != '#':
                    idx = r * width + c

                    if grid[r][c] == '@':
                        region_robots.append(idx)
                    elif grid[r][c] == 'S':
                        region_shelters.append(idx)

                    region.add_vertex_data(idx, idx)

                    if grid[r-1][c] != '#':
                        n_idx = idx-width
                        region.add_edge(idx, n_idx, weight)
                    if grid[r][c+1] != '#':
                        n_idx = idx+1
                        region.add_edge(idx, n_idx, weight)
                    if grid[r+1][c] != '#':
                        n_idx = idx+width
                        region.add_edge(idx, n_idx, weight)
                    if grid[r][c-1] != '#':
                        n_idx = idx-1
                        region.add_edge(idx, n_idx, weight)
        
        regions.append(region)
        robots.append(region_robots)
        shelters.append(region_shelters)

    nb_instructions = []
    for idx, region in enumerate(regions):
        # Separate the disconnected paths
        paths = []
        visited = [False] * region.size
        for start_vertex in range(region.size):
            if visited[start_vertex]:
                continue
            
            path = []
            queue = deque()
            queue.append(start_vertex)
            visited[start_vertex] = True
            while queue:
                node = queue.popleft()
                path.append(node)
                for neighbor in range(region.size):
                    if region.adj_matrix[node][neighbor] != 0 and not visited[neighbor]:
                        visited[neighbor] = True
                        queue.append(neighbor)
            paths.append(path)

        # Find which robot and shelter is in which path
        path_sets = [set(path) for path in paths]
        shelter_set = set(shelters[idx])

        robot_path = []
        robot_shelters = []

        for robot in robots[idx]:
            for path in path_sets:
                if robot in path:
                    robot_path.append(path)
                    reachable_shelters = [s for s in shelters[idx] if s in path]
                    robot_shelters.append(reachable_shelters)
                    break

        def in_different_shelters(state):
            return len(set(state)) == len(state) and all(pos in shelter_set for pos in state)

        # BFS with same movement in each path
        directions = ((-1, 0), (0, 1), (1, 0), (0, -1))
        height = heights[idx]
        width = widths[idx]

        next_pos = [[pos] * 4 for pos in range(region.size)]
        for pos in range(region.size):
            r, c = divmod(pos, width)
            if grids[idx][r][c] == '#':
                continue

            for d, (dr, dc) in enumerate(directions):
                nr, nc = r + dr, c + dc
                if 0 <= nr < height and 0 <= nc < width:
                    next_position = nr * width + nc
                    if region.adj_matrix[pos][next_position] != 0:
                        next_pos[pos][d] = next_position

        mem = set()
        start = tuple(robots[idx])
        queue = deque([(start, 0)])
        mem.add(start)

        print(
            f"[Region {idx}] grid={height}x{width}, robots={len(robots[idx])}, "
            f"comp_sizes={[len(p) for p in robot_path]}, shelters={len(shelters[idx])}",
            flush=True,
        )

        pops = 0
        shortest = None
        while queue:
            state, nb_inst = queue.popleft()
            pops += 1

            if pops % 250_000 == 0:
                print(
                    f"  [Region {idx}] pops={pops}, depth={nb_inst}, "
                    f"queue={len(queue)}, visited={len(mem)}",
                    flush=True,
                )

            if in_different_shelters(state):
                shortest = nb_inst
                break

            for d in range(4):
                next_state = tuple(next_pos[pos][d] for pos in state)
                if next_state not in mem:
                    mem.add(next_state)
                    queue.append((next_state, nb_inst + 1))

        print(
            f"[Region {idx}] done: shortest={shortest}, pops={pops}, visited={len(mem)}",
            flush=True,
        )

        nb_instructions.append(shortest)
        print(f"Region {idx}: {shortest} instructions")

    print(math.prod(nb_instructions))





DIRS = ((-1, 0), (0, 1), (1, 0), (0, -1))
INF = 10**9


def parse_grids(filename: str) -> list[list[str]]:
    grids, grid = [], []
    with open(filename) as f:
        for line in f:
            row = line.strip()
            if not row:
                if grid:
                    grids.append(grid)
                    grid = []
            else:
                grid.append(row)
    if grid:
        grids.append(grid)
    return grids


def solve_region(grid: list[str]) -> int:
    height, width = len(grid), len(grid[0])
    robots = [
        (r, c)
        for r in range(height)
        for c in range(width)
        if grid[r][c] == "@"
    ]
    k = len(robots)

    comp_sizes = []
    shelter_ids = []
    next_pos = []  # next_pos[i][d][u] -> v
    prev_pos = []  # prev_pos[i][d][v] -> list of predecessors u

    # Extract each robot's reachable component and re-index walkable tiles 0..n-1
    for r0, c0 in robots:
        coord_to_id = {(r0, c0): 0}
        coords = [(r0, c0)]
        q = deque([(r0, c0)])

        while q:
            r, c = q.popleft()
            for dr, dc in DIRS:
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < height
                    and 0 <= nc < width
                    and grid[nr][nc] != "#"
                    and (nr, nc) not in coord_to_id
                ):
                    coord_to_id[(nr, nc)] = len(coords)
                    coords.append((nr, nc))
                    q.append((nr, nc))

        n = len(coords)
        comp_sizes.append(n)
        shelter_ids.append([i for i, (r, c) in enumerate(coords) if grid[r][c] == "S"])

        nxt = [[0] * n for _ in range(4)]
        prv = [[[] for _ in range(n)] for _ in range(4)]
        for u, (r, c) in enumerate(coords):
            for d, (dr, dc) in enumerate(DIRS):
                # Stay on u if direction d hits a wall
                v = coord_to_id.get((r + dr, c + dc), u)
                nxt[d][u] = v
                prv[d][v].append(u)

        next_pos.append(nxt)
        prev_pos.append(prv)

    # Trivial 1-robot case: single reverse BFS
    if k == 1:
        n = comp_sizes[0]
        dist = [INF] * n
        q = deque(shelter_ids[0])
        for s in shelter_ids[0]:
            dist[s] = 0
        prv = prev_pos[0]
        while q:
            v = q.popleft()
            dv = dist[v] + 1
            for d in range(4):
                for u in prv[d][v]:
                    if dist[u] == INF:
                        dist[u] = dv
                        q.append(u)
        return dist[0]

    # Pairwise Pattern Database via reverse BFS for every pair (i, j)
    pairs = []
    for i in range(k):
        ni = comp_sizes[i]
        prvi = prev_pos[i]
        for j in range(i + 1, k):
            nj = comp_sizes[j]
            prvj = prev_pos[j]
            dist = [INF] * (ni * nj)
            q = deque()

            for si in shelter_ids[i]:
                base = si * nj
                for sj in shelter_ids[j]:
                    dist[base + sj] = 0
                    q.append((si, sj))

            while q:
                vi, vj = q.popleft()
                dv = dist[vi * nj + vj] + 1
                for d in range(4):
                    pi_list = prvi[d][vi]
                    pj_list = prvj[d][vj]
                    for ui in pi_list:
                        base = ui * nj
                        for uj in pj_list:
                            idx = base + uj
                            if dist[idx] == INF:
                                dist[idx] = dv
                                q.append((ui, uj))

            pairs.append((i, j, nj, dist))

    # For 2 robots, the pairwise PDB already holds the exact answer
    if k == 2:
        return pairs[0][3][0]

    # Bit-packing layout for multi-robot states (start state is all 0s -> code 0)
    shifts, masks = [], []
    total_bits = 0
    for n in comp_sizes:
        bits = max(1, (n - 1).bit_length())
        shifts.append(total_bits)
        masks.append((1 << bits) - 1)
        total_bits += bits

    # Reorder transition tables as [d][i][u] for cache-friendly inner loop
    next_by_dir = [[next_pos[i][d] for i in range(k)] for d in range(4)]
    k_range = range(k)

    h0 = max(d2[0] for _, _, _, d2 in pairs)
    if h0 >= INF:
        raise ValueError("No valid broadcast sequence exists for this region.")

    # A* with a bucket queue (Dial's algorithm)
    best_g = {0: 0}
    buckets = [[] for _ in range(h0 + 1)]
    buckets[h0].append((0, 0))
    f = h0

    while f < len(buckets):
        bucket = buckets[f]
        if not bucket:
            f += 1
            continue

        g, code = bucket.pop()
        if g != best_g[code]:
            continue

        # Consistent pairwise heuristic: g == f <=> h == 0 <=> all robots in shelters
        if g == f:
            return g

        pos = [(code >> shifts[i]) & masks[i] for i in k_range]
        ng = g + 1

        for d in range(4):
            nd = next_by_dir[d]
            npos = [nd[i][pos[i]] for i in k_range]

            ncode = 0
            for i in k_range:
                ncode |= npos[i] << shifts[i]
            if ncode == code:
                continue

            prev_g = best_g.get(ncode)
            if prev_g is not None and prev_g <= ng:
                continue

            h = 0
            for i, j, nj, d2 in pairs:
                val = d2[npos[i] * nj + npos[j]]
                if val > h:
                    h = val
                    if h >= INF:
                        break
            if h >= INF:
                continue

            best_g[ncode] = ng
            nf = ng + h
            if nf >= len(buckets):
                buckets.extend([] for _ in range(nf - len(buckets) + 1))
            buckets[nf].append((ng, ncode))

    raise ValueError("No solution found.")


def part2(filename: str = "input.txt") -> None:
    grids = parse_grids(filename)
    nb_instructions = []
    for idx, grid in enumerate(grids):
        shortest = solve_region(grid)
        nb_instructions.append(shortest)
        print(f"Region {idx}: {shortest} instructions", flush=True)

    print(f"Product: {math.prod(nb_instructions)}")


part2()

    