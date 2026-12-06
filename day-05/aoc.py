import timeit
from itertools import product
# from collections import Counter
# from functools import reduce


input = open("input.txt", "r").read()


def apply(curr, button):
    b = button.strip("[]")
    if b.startswith("*"):
        return curr*int(b[1:])
    if b.startswith("/"):
        return curr//int(b[1:])
    if b.startswith("b"):
        return curr//10
    if "->" in b:
        return int(str(curr).replace(b[0], b[3]))
    if b == "oct":
        return int(oct(curr)[2:])
    return curr*10+int(b)


def part_one(input: str) -> int:
    nums = set()
    buttons = input[:-2].split(" ")
    for bs in product(buttons, repeat=3):
        curr = 0
        for b in bs:
            curr = apply(curr, b)
        nums.add(curr)
    return sum(nums)


def part_two(input: str) -> int:
    buttons = input[:-1].split(" ")
    seen = [False]*10000
    stack = [0]

    while stack:
        curr = stack.pop()
        if seen[curr]:
            continue
        seen[curr] = True
        for b in buttons:
            v = apply(curr, b)
            if 0 <= v < 10000 and not seen[v]:
                stack.append(v)
    return sum(i for i, s in enumerate(seen) if s)


test_one = """[9] [*9] [/2] [1->9] [oct] [bksp]
"""
test_two = """
"""

print(part_one(test_one))
print(part_two(test_one))


iterations = 1
print(f"Time for part1: {
    timeit.timeit(globals=globals(),
                  stmt='print(part_one(input))',
                  number=iterations)
    / iterations
} sec")
print(f"Time for part2: {
    timeit.timeit(globals=globals(),
                  stmt='print(part_two(input))',
                  number=iterations)
    / iterations
} sec")
