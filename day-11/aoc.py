import timeit
# from collections import Counter
# from functools import reduce


input = open("input.txt", "r").read()


def execute(input, item: int) -> int:
    for instruction in input.splitlines():
        words = instruction.split(' ')
        op = words[3]
        add1 = words[2]
        add2 = words[4]

        if len(words) > 5:
            lt = words[7] == '<'
            limit = int(words[8])
            if (lt and item >= limit) or (not lt and item <= limit):
                continue

        if op == '+':
            if add1 == 'acc':
                item += int(add2)
            else:
                item += int(add1)
        if op == '-':
            if add1 == 'acc':
                item -= int(add2)
            else:
                item = int(add1) - item
    return item


def part_one(input: str) -> int:
    ans = 2026
    return execute(input, ans)


def part_two(input: str) -> int:
    ranges = [(2026, 2026)]
    for instruction in input.splitlines()[::-1]:
        words = instruction.split(' ')
        new_ranges = []
        for a, b in ranges:
            plus = words[3] == '+'
            if words[2] == 'acc':
                if plus:
                    na = a - int(words[4])
                    nb = b - int(words[4])
                else:
                    na = a + int(words[4])
                    nb = b + int(words[4])
            else:
                if plus:
                    nb = a - int(words[2])
                    na = b - int(words[2])
                else:
                    nb = - a + int(words[2])
                    na = - b + int(words[2])
            if len(words) > 5:
                limit = int(words[8])
                if words[7] == '<':
                    if a >= limit:
                        new_ranges.append((a, b))
                    elif a < limit <= b:
                        new_ranges.append((limit, b))
                    if limit <= na:
                        continue
                    elif na < limit <= nb:
                        new_ranges.append((na, limit-1))
                    elif limit > nb:
                        new_ranges.append((na, nb))
                else:
                    if b <= limit:
                        new_ranges.append((a, b))
                    elif a <= limit < b:
                        new_ranges.append((a, limit))
                    if limit >= nb:
                        continue
                    elif na <= limit < nb:
                        new_ranges.append((limit+1, nb))
                    elif limit < na:
                        new_ranges.append((na, nb))
            else:
                new_ranges.append(
                    ((na, nb)))
        new_ranges.sort()
        ranges = []
        for a, b in new_ranges:
            if ranges and a <= ranges[-1][1] + 1:
                ranges[-1] = (ranges[-1][0], max(ranges[-1][1], b))
            else:
                ranges.append((a, b))
    return sum(b - a + 1 for a, b in ranges)


test_one = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""
test_two = """
"""

print(part_one(test_one))
print(part_two(test_one))

iterations = 1
"""
print(f"Time for part1: {
    timeit.timeit(globals=globals(),
                  stmt='print(part_one(input))',
                  number=iterations)
    / iterations
} sec")
"""
print(f"Time for part2: {
    timeit.timeit(globals=globals(),
                  stmt='print(part_two(input))',
                  number=iterations)
    / iterations
} sec")
