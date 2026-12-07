import timeit
import numpy as np
# from collections import Counter
# from functools import reduce



def solve(instructions: str, variable_name: str):
    ids = set()
    for instruction in instructions.splitlines():
        words = instruction.split(' ')
        ids.add(words[0])
        if words[2] == "between":
            ids.add(words[3])
            ids.add(words[5])
        elif words[3] == 'from':
            ids.add(words[4])

    m, n = len(instructions.splitlines()), len(ids)
    indxs = {k: i for i, k in enumerate(ids)}
    b = np.zeros((m, 2), dtype=int)
    A = np.zeros((m, n), dtype=int)

    # build system of linear equations
    for i, instruction in enumerate(instructions.splitlines()):
        words = instruction.split(' ')
        j = indxs[words[0]]

        A[i, j] = 1

        if words[2] == "between":
            p = indxs[words[3]]
            q = indxs[words[5]]
            A[i, p] -= 1
            A[i, q] -= 1
            A[i, j] += 1
        elif words[2] == "at":
            x, y = map(int, words[3].split(','))
            b[i][0] = x
            b[i][1] = y
        elif words[3] == 'from':
            dx, dy = map(int, words[2].split(','))
            id2 = words[4]
            k = indxs[id2]
            A[i, k] -= 1
            b[i][0] += dx
            b[i][1] += dy

    solution, _, _, _ = np.linalg.lstsq(A, b, rcond=None)
    return solution[indxs[variable_name]]


def part_one(input: str) -> int:
    return solve(input, 'SHOVEL')


def part_two(input: str) -> int:
    return solve(input, 'X')

# GG is between X and DFVGMW
test_one = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is 0,0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""
test_two = """
"""

print(part_one(test_one))
# print(part_two(test_one))

input = open("input.txt", "r").read()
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
