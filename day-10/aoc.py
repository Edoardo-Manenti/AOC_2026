import timeit
import heapq
# from collections import Counter
# from functools import reduce


input = open("input.txt", "r").read()


def part_one(input: str) -> int:
    grid = [list(line) for line in input.splitlines()]

    def bfs(curr, steps, m, n):
        i, j = curr
        if grid[i][j] == 'S':
            return steps
        grid[i][j] = '#'
        result = 10**10
        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            ni, nj = i + dx, j + dy
            if 0 <= ni < m and 0 <= nj < n and grid[ni][nj] != '#':
                result = min(result, bfs((ni, nj), steps + 1, m, n))
        return result

    total = 1
    ans = 0
    for i in range(len(grid)):
        if not grid[i]:
            print(ans)
            total *= ans
            ans = 0
        for j in range(len(grid[i])):
            if grid[i][j] == '@':
                ans += bfs((i, j), 0, len(grid), len(grid[i]))
    total *= ans
    return total


DIR = [(0, 1), (1, 0), (0, -1), (-1, 0)]


def populate(grid, costs, ends):
    def bfs(curr, distance):
        i, j = curr
        if distance >= costs[i][j]:
            return
        costs[i][j] = distance
        for dx, dy in DIR:
            ni, nj = i + dx, j + dy
            if grid[ni][nj] == '#':
                continue
            bfs((ni, nj), distance + 1)

    for end in ends:
        bfs(end, 0)


def move(grid, curr, dir):
    out = []
    for i, j in curr:
        ni, nj = i + dir[0], j + dir[1]
        if grid[ni][nj] == '#':
            out.append((i, j))
            continue
        out.append((ni, nj))
    return tuple(out)


def next(grid, curr):
    out = []
    for dir in DIR:
        out.append(move(grid, curr, dir))
    return out


def heuristic(steps, curr, costs):
    out = 0
    for indx, (i, j) in enumerate(curr):
        out = max(out, costs[i][j])
    return steps + out


def solve_problem(grid, costs, starts, ends):
    populate(grid, costs, ends)
    visited = {}
    pq = [(heuristic(0, starts, costs), 0, tuple(starts))]

    while pq:
        _, steps, curr = heapq.heappop(pq)
        if all(grid[i][j] == 'S' for i, j in curr):
            return steps
        for nexts in next(grid, curr):
            if nexts not in visited or steps + 1 < visited[nexts]:
                visited[nexts] = steps+1
                heapq.heappush(pq, (heuristic(steps+1, nexts, costs),
                               steps + 1, nexts))
    return -1


def part_two(input: str) -> int:
    grid = [list(line) for line in input.splitlines()]
    problems = []
    starts = []
    ends = []
    costs = []
    for i in range(len(grid)):
        if not grid[i]:
            problems.append((starts, ends))
            starts = []
            ends = []
            costs.append([])
            continue
        costs.append([10**10] * len(grid[i]))
        for j in range(len(grid[i])):
            if grid[i][j] == '@':
                starts.append((i, j))
            elif grid[i][j] == 'S':
                ends.append((i, j))
    problems.append((starts, ends))

    ans = 1
    for starts, ends in problems:
        t = solve_problem(grid, costs, starts, ends)
        ans *= t
    return ans


test_one = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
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
