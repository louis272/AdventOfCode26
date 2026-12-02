# Part 1
# Finds the travel distance
def part1():
    pattern = ['r', 'o', 'y', 'g', 'b', 'v']
    filename = "input.txt"
    program = []

    with open(filename) as f:
        while True:
            char = f.read(1)
            if not char:
                break
            program.append(char)

    dist = 0
    last_idx = 0
    current_idx = 0
    for waypoint in program:
        current_point = pattern[current_idx % len(pattern)]
        if waypoint == current_point:
            current_idx += len(pattern)
        else:
            while waypoint != current_point:
                current_idx += 1
                current_point = pattern[current_idx % len(pattern)]
                
        dist += (current_idx - last_idx)
        last_idx = current_idx

    print(dist)

part1()


# Part 2
# Finds the longest program
def part2():
    pattern = ['r', 'o', 'y', 'g', 'b', 'v']
    filename = "input.txt"
    program = []

    with open(filename) as f:
        while True:
            char = f.read(1)
            if not char:
                break
            if char in pattern:
                program.append(char)

    def find_furthest(current):
        p = pattern.copy()
        idx = 0
        for i in range(len(p)):
            if current == p[i]:
                idx = i
                break
        
        distances = []
        dist = len(p) - idx
        while dist != len(p):
            distances.append(dist)
            dist += 1

        distances.append(len(p))

        dist = 1
        while dist < distances[0]:
            distances.append(dist)
            dist += 1

        while len(distances) > 0:
            max_idx = distances.index(max(distances))
            max_c = p[max_idx]
            if max_c in program:
                return max_c, distances[max_idx]

            distances.pop(max_idx)
            p.pop(max_idx)

        return '-', -1

    start_waypoint = 'r'
    current_waypoint = start_waypoint
    longest_path = []
    longest_dist = 0

    while program:
        c, dist = find_furthest(current_waypoint)
        longest_path.append(c)
        program.remove(c)
        longest_dist += dist
        current_waypoint = c

    print(longest_path)
    print(longest_dist)

part2()