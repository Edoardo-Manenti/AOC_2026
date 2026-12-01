import timeit
# from collections import Counter
# from functools import reduce


input = open("input.txt", "r").read()


def part_one(input: str) -> int:
    pass


def part_two(input: str) -> int:
    pass


test_one = """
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
