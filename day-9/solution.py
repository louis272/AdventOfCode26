from enum import Enum
from collections import deque

class Trace(Enum):
    VERT = ('|', 2)
    HORI = ('-', 3)
    BERI = ('F', 5)
    BELE = ('7', 7)
    ABRI = ('L', 11)
    ABLE = ('J', 13)

    @property
    def char(self):
        return self.value[0]

    @property
    def time(self):
        return self.value[1]

TRACE_CONN = {
    Trace.VERT: ("above", "below"),
    Trace.HORI: ("left", "right"),
    Trace.BERI: ("below", "right"),
    Trace.BELE: ("below", "left"),
    Trace.ABRI: ("above", "right"),
    Trace.ABLE: ("above", "left"),
}

TRACE_CONN_POS = {
    Trace.VERT: ((-1, 0), (1, 0)),
    Trace.HORI: ((0, -1), (0, 1)),
    Trace.BERI: ((1, 0),  (0, 1)),
    Trace.BELE: ((1, 0),  (0, -1)),
    Trace.ABRI: ((-1, 0), (0, 1)),
    Trace.ABLE: ((-1, 0), (0, -1)),
}

# O(1) lookups for Trace enum
CHAR_TO_TRACE = {t.char: t for t in Trace}
CHAR_TO_CONN = {t.char: TRACE_CONN_POS[t] for t in Trace}

def find_connection(pcb, r, c):
    above = pcb[r-1][c] if r > 0 else '#'
    right = pcb[r][c+1] if c + 1 < len(pcb[r]) else '#'
    below = pcb[r+1][c] if r + 1 < len(pcb) else '#'
    left  = pcb[r][c-1] if c > 0 else '#'

    # Neighbor pointing towards
    must_above = above in ("|", "F", "7")
    must_right = right in ("-", "7", "J")
    must_below = below in ("|", "L", "J")
    must_left  = left  in ("-", "F", "L")

    # Neighbor might connect
    can_above = must_above or above == "."
    can_right = must_right or right == "."
    can_below = must_below or below == "."
    can_left  = must_left  or left == "."

    forced = {
        "above": must_above,
        "right": must_right,
        "below": must_below,
        "left" : must_left,
    }

    allowed = {
        "above": can_above,
        "right": can_right,
        "below": can_below,
        "left" : can_left,
    }

    conn = []
    for trace, conns in TRACE_CONN.items():
        conns_allowed = all(allowed[co] for co in conns)
        no_forced_conns = all(not forced[co] for co in forced if co not in conns)

        if conns_allowed and no_forced_conns:
            conn.append(trace.char)

    return conn[0] if len(conn) == 1 else None


# Part 1
def part1():
    filename = "input.txt"

    pcb = []

    with open(filename) as f:
        for line in f:
            row = []
            for c in line.strip():
                row.append(c)
            pcb.append(row)

    changed = True
    while changed:
        changed = False
        for r in range(len(pcb)):
            for c in range(len(pcb[r])):
                if pcb[r][c] == '.':
                    conn = find_connection(pcb, r, c)
                    if conn is not None:
                        pcb[r][c] = conn
                        changed = True

    print_time = 0
    for r in range(len(pcb)):
        for c in range(len(pcb[r])):
            if pcb[r][c] != '#' and pcb[r][c] != '.':
                base_time = next(trace.time for trace in Trace if trace.char == pcb[r][c])
                factor = 1 + r + c * 1000
                print_time += base_time * factor

    print(print_time)

part1()


# Part 2
def part2():
    filename = "input.txt"

    pcb = []

    with open(filename) as f:
        for line in f:
            row = []
            for c in line.strip():
                row.append(c)
            pcb.append(row)

    height = len(pcb)
    width = len(pcb[0])

    changed = True
    while changed:
        changed = False
        for r in range(len(pcb)):
            for c in range(len(pcb[r])):
                if pcb[r][c] == '.':
                    conn = find_connection(pcb, r, c)
                    if conn is not None:
                        pcb[r][c] = conn
                        changed = True

    def inspect_trace(r, c):
        must_dirs = set()
        poss_dirs = set()

        neighbors = (
            ("above", r - 1, c),
            ("below", r + 1, c),
            ("left",  r, c - 1),
            ("right", r, c + 1),
        )

        for dir, nr, nc in neighbors:
            if not (0 <= nr < height and 0 <= nc < width):
                continue
            trace = pcb[nr][nc]
            if trace == '#':
                continue
            if trace == '.':
                poss_dirs.add(dir)
            else:
                for dr, dc in CHAR_TO_CONN[trace]:
                    if nr + dr == r and nc + dc == c:
                        must_dirs.add(dir)
                        poss_dirs.add(dir)
                        break

        return must_dirs, poss_dirs

    def valid_choices(must_dirs, poss_dirs):
        choices = []
        for t, conns in TRACE_CONN.items():
            if must_dirs.issubset(conns) and set(conns).issubset(poss_dirs):
                choices.append(t.char)
        
        return choices

    def is_valid_chain(r, c):
        start = pcb[r][c]
        if start in ('#', '.'):
            return True

        conn1, _ = CHAR_TO_CONN[start]
        curr_r, curr_c = r + conn1[0], c + conn1[1]
        prev_r, prev_c = r, c
        steps = 1

        while (curr_r, curr_c) != (r, c):
            if not (0 <= curr_r < height and 0 <= curr_c < width):
                return False
            curr_t = pcb[curr_r][curr_c]
            if curr_t == '.':
                return True
            if curr_t == '#':
                return False

            next_r, next_c = -1, -1
            for dr, dc in CHAR_TO_CONN[curr_t]:
                nr, nc = curr_r + dr, curr_c + dc
                if (nr, nc) != (prev_r, prev_c):
                    next_r, next_c = nr, nc
                    break

            if next_r == -1:
                return False

            prev_r, prev_c = curr_r, curr_c
            curr_r, curr_c = next_r, next_c
            steps += 1

        return steps == sum(1 for r in range(height) for c in range(width) if pcb[r][c] != '#')

    def propagate(q, undo):
        while q:
            r, c = q.popleft()
            if pcb[r][c] != '.':
                continue

            must_dirs, poss_dirs = inspect_trace(r, c)
            if len(must_dirs) > 2 or len(poss_dirs) < 2:
                return False

            if len(must_dirs) == 2 or len(poss_dirs) == 2:
                choices = valid_choices(must_dirs, poss_dirs)
                if len(choices) != 1:
                    return False
                pcb[r][c] = choices[0]
                undo.append((r, c))
                if not is_valid_chain(r, c):
                    return False
                enqueue_neighbors(r, c, q)

        return True

    def enqueue_neighbors(r, c, q):
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < height and 0 <= nc < width and pcb[nr][nc] == '.':
                q.append((nr, nc))

    def rollback(undo):
        for r, c in undo:
            pcb[r][c] = '.'

    def solve(q):
        undo = []
        if not propagate(q, undo):
            rollback(undo)
            return False

        best_trace = None
        best_choices = None

        for r in range(height):
            for c in range(width):
                if pcb[r][c] != '.':
                    continue

                must_dirs, poss_dirs = inspect_trace(r, c)
                if len(must_dirs) > 2 or len(poss_dirs) < 2:
                    rollback(undo)
                    return False

                choices = valid_choices(must_dirs, poss_dirs)
                if not choices:
                    rollback(undo)
                    return False

                if best_trace is None or len(choices) < len(best_choices):
                    best_trace = (r, c)
                    best_choices = choices
                    if len(best_choices) == 2:
                        break

            if best_choices is not None and len(best_choices) == 2:
                break

        if best_trace is None:
            return True

        r, c = best_trace
        for choice_char in best_choices:
            pcb[r][c] = choice_char
            if is_valid_chain(r, c):
                next_q = deque()
                enqueue_neighbors(r, c, next_q)
                if solve(next_q):
                    return True
            pcb[r][c] = '.'

        rollback(undo)
        return False
    
    start_q = deque((r, c) for r in range(height) for c in range(width) if pcb[r][c] == '.')

    if solve(start_q):
        print_time = 0
        for r in range(len(pcb)):
            for c in range(len(pcb[r])):
                if pcb[r][c] != '#' and pcb[r][c] != '.':
                    base_time = next(trace.time for trace in Trace if trace.char == pcb[r][c])
                    factor = 1 + r + c * 1000
                    print_time += base_time * factor

        print(print_time)

part2()

    