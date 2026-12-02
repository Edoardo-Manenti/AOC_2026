import timeit
from collections import Counter
# from functools import reduce


input = open("input.txt", "r").read()
ways = "roygbv"

next = [[0 for _ in range(len(ways))] for _ in range(len(ways))]
for i in range(len(ways)):
    for j in range(len(ways)):
        if i == j:
            next[i][j] = len(ways)
            continue
        if i < j:
            next[i][j] = j - i
        else:
            next[i][j] = len(ways) - (i - j)
indexes = {ways[i]: i for i in range(len(ways))}


def part_one(input: str) -> int:
    ans = 0
    curr = 0
    for p in input.strip():
        jump = next[curr % len(ways)][indexes[p]]
        curr = (curr + jump) % len(ways)
        ans += jump
    return ans


def part_two(input: str) -> int:
    ans = 0
    target = len(input.strip())
    fm = Counter(input.strip())
    curr = 0
    length = 0
    while length < target:
        for i in range(len(ways)):
            if fm[ways[curr - i]] > 0:
                jump = next[curr][curr-i]
                curr = (curr-i+len(ways)) % len(ways)
                ans += jump
                fm[ways[curr-i]] -= 1
                length += 1
                break
    return ans


test_one = """
vbgyor
"""
test_two = """
roygbvroygbvroygbv
"""

print(part_one(test_one))
print(part_two(test_two))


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
