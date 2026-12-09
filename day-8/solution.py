import math

# Part 1
def part1():
    filename = "input.txt"

    with open(filename) as f:
        lines = f.readlines()
        seed = lines[0].strip().split(': ')[1]
        start = int(lines[1].strip().split(': ')[1])
        length = int(lines[2].strip().split(': ')[1])

    ext_seed = seed
    step = 1
    while len(ext_seed) < start + length:
        seq = ext_seed[step-1:step-1+step]
        ext_seed = ext_seed + seq[::-1]
        step += 1
    
    password = ext_seed[start-1:start-1+length]
    print(password)

part1()


# Part 2
def part2():
    filename = "input.txt"

    with open(filename) as f:
        lines = f.readlines()
        seed = lines[0].strip().split(': ')[1]
        start = int(lines[1].strip().split(': ')[1])
        length = int(lines[2].strip().split(': ')[1])

    start += 100000000000000

    # The first element of a step s is
    # fe = len(seed) + s * (s - 1) / 2 + 1

    # The i-th element added at step s is
    # ie = 2 * s - i

    def char_at(ie, seed):
        n = len(seed)
        while ie > n:
            s = (1 + math.isqrt(1 + 8 * (ie - n))) // 2
            r = math.isqrt(1 + 8 * (ie - n))
            s = (-1 + r) // 2 if r * r == (1 + 8 * (ie - n)) else (r + 1) // 2
            i = ie - n - s * (s - 1) // 2
            ie = 2 * s - i
        return seed[ie - 1]

    password = "".join(char_at(i, seed) for i in range(start, start + length))
    print(password)

part2()

    