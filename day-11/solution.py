from collections import deque

# Part 1
def part1():
    filename = "input.txt"

    insts = deque()

    with open(filename) as f:
        for line in f:
            expr = line.strip().split(' ')
            if len(expr) == 5:
                e1 = expr[2]
                e2 = expr[4]
                op = expr[3]
                insts.append((e1, e2, op))
            elif len(expr) == 9:
                e1 = expr[2]
                e2 = expr[4]
                op = expr[3]
                cmp = expr[7]
                e3 = expr[8]
                insts.append(((e1, e2, op), cmp, e3))
            else:
                print("Strange input")

    def eval_inst(i, acc):
        if i[0] == "acc":
            return eval(f"{acc} {i[2]} {int(i[1])}")
        else:
            return eval(f"{int(i[0])} {i[2]} {acc}")
    
    acc = 2026
    for i in insts:
        if isinstance(i[0], str):
            acc = eval_inst(i, acc)
        elif isinstance(i[0], tuple):
            if eval(f"{acc} {i[1]} {int(i[2])}"):
                acc = eval_inst(i[0], acc)

    print(acc)

part1()


# Part 2
def part2():
    filename = "input.txt"

    insts = deque()

    with open(filename) as f:
        for line in f:
            expr = line.strip().split(' ')
            if len(expr) == 5:
                e1 = expr[2]
                e2 = expr[4]
                op = expr[3]
                insts.append((e1, e2, op))
            elif len(expr) == 9:
                e1 = expr[2]
                e2 = expr[4]
                op = expr[3]
                cmp = expr[7]
                e3 = expr[8]
                insts.append(((e1, e2, op), cmp, e3))
            else:
                print("Strange input")

    def eval_inst(i, lo, hi):
        if i[0] == "acc":
            val = int(i[1])
            if i[2] == "+":
                return (lo - val, hi - val)
            elif i[2] == "-":
                return (lo + val, hi + val)
        else:
            val = int(i[0])
            return (val - hi, val - lo)

    def clip(lo, hi, cmp, val, negate):
        if not negate:
            if cmp == "<":
                hi = min(hi, val - 1)
            elif cmp == ">":
                lo = max(lo, val + 1)
        else:
            if cmp == "<":
                lo = max(lo, val)
            elif cmp == ">":
                hi = min(hi, val)
        return (lo, hi) if lo <= hi else None

    def merge(intervals):
        if not intervals:
            return []
        intervals.sort()
        merged = [intervals[0]]
        for lo, hi in intervals[1:]:
            prev_lo, prev_hi = merged[-1]
            if lo <= prev_hi + 1:
                merged[-1] = (prev_lo, max(prev_hi, hi))
            else:
                merged.append((lo, hi))
        return merged

    accs = [(2026, 2026)]
    for i in reversed(insts):
        next_accs = []
        for lo, hi in accs:
            if isinstance(i[0], str):
                next_accs.append(eval_inst(i, lo, hi))
            elif isinstance(i[0], tuple):
                value = int(i[2])
                prev_lo, prev_hi = eval_inst(i[0], lo, hi)
                
                valable = clip(prev_lo, prev_hi, i[1], value, False)
                if valable:
                    next_accs.append(valable)
                
                not_valable = clip(lo, hi, i[1], value, True)
                if not_valable:
                    next_accs.append(not_valable)
        
        accs = merge(next_accs)

    print(sum(hi - lo + 1 for lo, hi in accs))

part2()

    