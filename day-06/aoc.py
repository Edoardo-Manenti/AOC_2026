import timeit
from collections import defaultdict
import numpy as np
# from collections import Counter
# from functools import reduce


input = open("input.txt", "r").read()
connections = [(int(line.split('-')[0]),
                map(int, line.split('-')[1].split(',')))
               for line in input.splitlines()]
grid = defaultdict(set)
for id, conns in connections:
    for conn in conns:
        grid[id].add(conn)
        grid[conn].add(id)


def part_one(input: str) -> int:
    ring = set(id for id, conns in grid.items() if len(conns) <= 3)
    middle = set(id for id, conns in grid.items() if len(conns) > 3)

    while middle:
        new_ring = set()
        for id in ring:
            for conn in grid[id]:
                if conn in middle:
                    new_ring.add(conn)
                    middle.remove(conn)
        ring = new_ring
    return ring.pop()


def part_two(input: str) -> int:
    square = int(len(grid) ** 0.5)
    corners = set(id for id, conns in grid.items() if len(conns) == 2)
    middle = set(id for id, conns in grid.items() if len(conns) > 3)
    dp = [0 for _ in range(square)]
    lights = {}

    # start from a random corner
    start = corners.pop()
    dp[0] = start
    lights[start] = (0, 0)

    def place(i, j, id):
        dp[j] = id
        lights[id] = (i, j)

    # populate first row
    for j in range(1, square):
        for conn in grid[dp[j-1]]:
            if conn in lights or conn in middle:
                continue
            place(0, j, conn)
            break

    # every row builds on the previous row
    prev = dp
    # populate remaining lights
    for i in range(1, square):
        for j in range(square):
            for conn in grid[prev[j]]:
                if conn in lights:
                    continue
                place(i, j, conn)
            prev = dp

    Ax, Ay = lights[1]
    Bx, By = lights[2]
    Cx, Cy = lights[3]
    Dx, Dy = lights[2026]  # target light

    # build matrix of points
    P = np.array([
        [Ax, Bx, Cx],
        [Ay, By, Cy],
        [1, 1, 1]]
    )

    # build matrix of given points in new space
    Pp = np.array([
        [47, 29, 56],
        [30, 59, 35],
        [1, 1, 1]]
    )

    # build M (affine transformation matrix)
    M = Pp @ np.linalg.inv(P)

    # calculate D coordinates in new space
    return (M @ np.array([Dx, Dy, 1]))[:2]


test_one = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""
test_two = """
"""

# print(part_one(test_one))
# print(part_two(test_one))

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
