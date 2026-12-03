# Part 1
# Finds the number of squares
def part1():
    filename = "input.txt"
    tree = '#'
    forest = []

    with open(filename) as f:
        while True:
            row = f.readline().strip()
            if row == "":
                break
            line = []
            for p in row:
                line.append(p)
            forest.append(line)

    def count_squares(row, col):
        count = 0
        for c in range(col+1, len(forest[row])):
            if forest[row][c] == tree:
                r = row + (c - col)
                if r < len(forest):
                    if forest[r][col] == tree:
                        if forest[r][c] == tree:
                            count += 1
        return count

    nb_squares = 0
    for row in range(len(forest)):
        for col in range(len(forest[row])):
            if forest[row][col] == tree:
                nb_squares += count_squares(row, col)

    print(nb_squares)

part1()


# Part 2
# Finds the number of squares, also rotated ones
def part2():
    filename = "input.txt"
    tree = '#'
    forest = []

    with open(filename) as f:
        while True:
            row = f.readline().strip()
            if row == "":
                break
            line = []
            for p in row:
                line.append(p)
            forest.append(line)

    trees = set()
    for row in range(len(forest)):
        for col in range(len(forest[row])):
            if forest[row][col] == tree:
                trees.add((row, col))

    nb_squares = 0
    for t1 in trees:
        r1, c1 = t1
        for t2 in trees:
            if t1 == t2:
                continue
            
            r2, c2 = t2
            dr, dc = r2 - r1, c2 - c1  # Side vector v, w = v rotated by 90 degrees 
            r3, c3 = r1 + dc, c1 - dr  # Corner t1 + w
            r4, c4 = r2 + dc, c2 - dr  # Corner t2 + w

            if (r3, c3) in trees and (r4, c4) in trees:
                nb_squares += 1

    nb_squares = nb_squares // 4  # Every square is counted once per corner

    print(nb_squares)

part2()