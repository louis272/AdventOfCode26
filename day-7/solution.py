import numpy as np
from enum import Enum
from typing import NamedTuple

# Part 1
def part1():
    filename = "input.txt"

    class Var(NamedTuple):
        x: int
        y: int

    class Add(NamedTuple):
        src: str
        dx: int
        dy: int

    class Moy(NamedTuple):
        p1: str
        p2: str

    exprs = {}
    with open(filename) as f:
        for line in f:
            l = line.strip().split(' ')
            if l[2] == "at":
                p = l[3].split(',')
                exprs.setdefault(l[0], Var(int(p[0]), int(p[1])))
            elif l[2] == "between":
                exprs.setdefault(l[0], Moy(l[3], l[5]))
            elif l[3] == "from":
                p = l[2].split(',')
                exprs.setdefault(l[0], Add(l[4], int(p[0]), int(p[1])))

    def search(name):
        expr = exprs.get(name)
        if isinstance(expr, Var):
            return (expr.x, expr.y)
        elif isinstance(expr, Add):
            next = search(expr.src)
            return (next[0] + expr.dx, next[1] + expr.dy)
        elif isinstance(expr, Moy):
            e1 = search(expr.p1)
            e2 = search(expr.p2)
            return ((e1[0] + e2[0]) // 2, (e1[1] + e2[1]) // 2)
    
    print(search("SHOVEL"))


part1()


# Part 2
def part2(filename="input.txt"):
    var_index = {}

    def idx(name):
        return var_index.setdefault(name, len(var_index))

    equations = []
    with open(filename) as f:
        for line in f:
            parts = line.strip().split()
            if not parts:
                continue

            target = idx(parts[0])
            if parts[2] == "at":
                x, y = map(int, parts[3].split(","))
                equations.append(({target: 1.0}, x, y))
            elif parts[2] == "between":
                p1, p2 = idx(parts[3]), idx(parts[5])
                equations.append(({target: 2.0, p1: -1.0, p2: -1.0}, 0, 0))
            elif parts[3] == "from":
                dx, dy = map(int, parts[2].split(","))
                src = idx(parts[4])
                equations.append(({target: 1.0, src: -1.0}, dx, dy))

    A = np.zeros((len(equations), len(var_index)))
    bx = np.zeros(len(equations))
    by = np.zeros(len(equations))

    for row, (terms, rx, ry) in enumerate(equations):
        for col, coef in terms.items():
            A[row, col] += coef
        bx[row], by[row] = rx, ry

    sol_x, *_ = np.linalg.lstsq(A, bx, rcond=None)
    sol_y, *_ = np.linalg.lstsq(A, by, rcond=None)

    xi = var_index["X"]
    print(f"{round(sol_x[xi])},{round(sol_y[xi])}")


part2()

    