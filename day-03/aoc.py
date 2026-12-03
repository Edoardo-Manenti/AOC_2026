import timeit
# from collections import Counter
# from functools import reduce


input = open("input.txt", "r").read()


def part_one(input: str) -> int:
    # rows = [0]*m
    # for i in range(m):
    #    row = 0
    #    for j in range(n):
    #        if mat[i][j] == '#':
    #            row |= 1 << j
    #    rows[i] = row
    # for i in range(m):
    #    for j in range(i+1, m):
    #        if (rows[i] & rows[j]) != 0:
    #            squares = bin(rows[i] & rows[j]).count('1')
    #            ans += squares * (squares - 1) // 2
    ans = 0
    mat = [list(line) for line in input.splitlines()]
    m, n = len(mat), len(mat[0])
    for i in range(m):
        for j in range(n):
            if mat[i][j] != '#':
                continue
            for k in range(j+1, n):
                if mat[i][k] == '#':
                    if 0 <= i+k-j < m and mat[i+(k-j)][j] == '#' and mat[i+k-j][k] == '#':
                        ans += 1

    return ans


def part_two(input: str) -> int:
    ans = 0
    mat = [list(line) for line in input.splitlines()]
    m, n = len(mat), len(mat[0])
    for i in range(m):
        for j in range(n):
            if mat[i][j] != '#':
                continue
            # even squares
            for k in range(j+1, n):
                if mat[i][k] == '#':
                    if 0 <= i+k-j < m and mat[i+(k-j)][j] == '#' and mat[i+k-j][k] == '#':
                        ans += 1
    for i in range(m):
        for j in range(n):
            if mat[i][j] != '#':
                continue
            # odd squares
            for k in range(i+1, m):
                for x in range(j+1, n):
                    if mat[k][x] != '#':
                        continue
                    if ((0 <= i+x-j < m and 0 <= j-k+i < n and mat[i+x-j][j-k+i] == '#') and
                            (0 <= x-j+k < m and 0 <= x-k+i < n and mat[x-j+k][x-k+i] == '#')):
                        ans += 1
    return ans


def beautiful_solution(input: str) -> int:
    trees = {x+y*1j for y, row in enumerate(input.splitlines())
             for x, c in enumerate(row) if c == '#'}
    part1 = part2 = 0
    for a in trees:
        for b in trees:
            if (d := b-a).real <= 0 or d.imag < 0:
                continue
            if (a+(v := d*1j) in trees) and (b+v in trees):
                part1 += d.imag == 0
                part2 += 1
    return part1, part2


test_one = """#.#.#
.....
#.#.#
.....
#.#.#
"""
test_two = """....#..
.......
#......
.......
......#
.......
..#....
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
print(f"Time for beatifull_solution: {
    timeit.timeit(globals=globals(),
                  stmt='print(beautiful_solution(input))',
                  number=iterations)
    / iterations
} sec")
