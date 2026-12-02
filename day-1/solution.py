# Part 1
# Finds the n most common IDs in a list
def part1():
    filename = "input.txt"
    ids = {}

    with open(filename) as f:
        for line in f:
            id = int(line)
            if id in ids:
                ids[id] += 1
            else:
                ids[id] = 1

    nb_ids = 3
    result = 1
    for _ in range(nb_ids):
        #max_k = max(ids, key=ids.get)
        max_k = None
        max_v = 0
        for k, v in ids.items():
            if v > max_v:
                max_v = v
                max_k = k
        result *= max_k
        ids.pop(max_k)

    print(result)

part1()

# Part 2
# Finds the n least common IDs in a list
def part2():
    filename = "input.txt"
    ids = {}

    with open(filename) as f:
        for line in f:
            id = int(line)
            if id in ids:
                ids[id] += 1
            else:
                ids[id] = 1

    nb_ids = 3
    result = 1
    for _ in range(nb_ids):
        #min_k = min(ids, key=ids.get)
        min_k = None
        min_v = float('inf')
        for k, v in ids.items():
            if v < min_v:
                min_v = v
                min_k = k
        result *= min_k
        ids.pop(min_k)

    print(result)

part2()