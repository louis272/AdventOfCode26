from enum import Enum

# Part 1
def part1():
    filename = "input.txt"
    
    class Operation(Enum):
        APPEND = 1
        MULTIPLY = 2
        DIVIDE = 3
        REPLACE = 4
        OCT = 5
        BKSP = 6

    buttons = []

    with open(filename) as f:
        tmp = f.readline().strip().replace('[', '').replace(']', '').split(' ')
        for b in tmp:
            if not b:
                continue
            match b:
                case 'oct':
                    buttons.append((Operation.OCT, 0))
                case 'bksp':
                    buttons.append((Operation.BKSP, 0))
                case _ if b.isnumeric():
                    buttons.append((Operation.APPEND, int(b)))
                case _ if b.startswith('*'):
                    buttons.append((Operation.MULTIPLY, int(b.removeprefix('*'))))
                case _ if b.startswith('/'):
                    buttons.append((Operation.DIVIDE, int(b.removeprefix('/'))))
                case _ if '->' in b:
                    src, dst = b.split('->')
                    buttons.append((Operation.REPLACE, (int(src), int(dst))))

    def apply(curr, op):
        match op[0]:
            case Operation.APPEND:
                return op[1] if curr == 0 else curr * 10 + op[1]
            case Operation.MULTIPLY:
                return curr * op[1]
            case Operation.DIVIDE:
                return curr // op[1]
            case Operation.REPLACE:
                return int(str(curr).replace(str(op[1][0]), str(op[1][1])))
            case Operation.OCT:
                return int(format(curr, 'o'))
            case Operation.BKSP:
                return curr // 10
        return curr

    max_nb_buttons = 3
    numbers = {0}
    current = [0]
    for _ in range(max_nb_buttons):
        next = []
        for curr in current:
            for op in buttons:
                v = apply(curr, op)
                if v not in numbers:
                    numbers.add(v)
                    next.append(v)
        current = next

    print(sum(numbers))

part1()


# Part 2
def part2():
    filename = "input.txt"
    
    class Operation(Enum):
        APPEND = 1
        MULTIPLY = 2
        DIVIDE = 3
        REPLACE = 4
        OCT = 5
        BKSP = 6

    buttons = []

    with open(filename) as f:
        tmp = f.readline().strip().replace('[', '').replace(']', '').split(' ')
        for b in tmp:
            if not b:
                continue
            match b:
                case 'oct':
                    buttons.append((Operation.OCT, 0))
                case 'bksp':
                    buttons.append((Operation.BKSP, 0))
                case _ if b.isnumeric():
                    buttons.append((Operation.APPEND, int(b)))
                case _ if b.startswith('*'):
                    buttons.append((Operation.MULTIPLY, int(b.removeprefix('*'))))
                case _ if b.startswith('/'):
                    buttons.append((Operation.DIVIDE, int(b.removeprefix('/'))))
                case _ if '->' in b:
                    src, dst = b.split('->')
                    buttons.append((Operation.REPLACE, (int(src), int(dst))))

    def apply(curr, op):
        match op[0]:
            case Operation.APPEND:
                return op[1] if curr == 0 else curr * 10 + op[1]
            case Operation.MULTIPLY:
                return curr * op[1]
            case Operation.DIVIDE:
                return curr // op[1]
            case Operation.REPLACE:
                return int(str(curr).replace(str(op[1][0]), str(op[1][1])))
            case Operation.OCT:
                return int(format(curr, 'o'))
            case Operation.BKSP:
                return curr // 10
        return curr

    max_value = 9999
    numbers = {0}
    current = [0]
    while current:
        next = []
        for curr in current:
            for op in buttons:
                v = apply(curr, op)
                if v > max_value:
                    continue
                if v not in numbers:
                    numbers.add(v)
                    next.append(v)
        current = next

    print(sum(numbers))

part2()

