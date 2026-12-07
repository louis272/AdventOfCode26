# Part 1
# Finds
def part1():
    filename = "input_test.txt"

    with open(filename) as f:
        barcodes = [line.strip() for line in f if line.strip()]

    def min_instructions(barcode):
        L = len(barcode)
        for k in range(1, L + 1):
            slots = {}
            ok = True
            for i, c in enumerate(barcode):
                if c == '?':
                    continue
                j = i % k
                if j in slots and slots[j] != c:
                    ok = False
                    break
                slots[j] = c
            if ok:
                return k
        return L

    total = sum(min_instructions(b) for b in barcodes)
    print(total)

part1()


# Part 2
# Finds
def part2():
    filename = "input.txt"

    with open(filename) as f:
        tmp = [line.strip() for line in f if line.strip()]
        barcodes = [color for line in tmp for color in line]

    print(barcodes)

    def min_instructions(barcode):
        L = len(barcode)
        for k in range(1, L + 1):
            slots = {}
            ok = True
            for i, c in enumerate(barcode):
                if c == '?':
                    continue
                j = i % k
                if j in slots and slots[j] != c:
                    ok = False
                    break
                slots[j] = c
            if ok:
                return k
        return L

    print(min_instructions(barcodes))

part2()

