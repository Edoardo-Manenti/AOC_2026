import timeit
from collections import Counter
from functools import reduce


input = open("input.txt", "r").read()
parts = Counter(input.split())
ids = [v for k, v in sorted(
    ((freq, id) for id, freq in parts.items()))]


def part_one(input: str) -> int:
    return reduce(lambda x, y: x*y, map(int, ids[-3:]))


def part_two(input: str) -> int:
    return reduce(lambda x, y: x*y, map(int, ids[:3]))


test_one = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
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
