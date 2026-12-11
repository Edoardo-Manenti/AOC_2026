import timeit
from pathlib import Path


# Directions are up, left, down, right.
DIRECTIONS = ((-1, 0), (0, -1), (1, 0), (0, 1))
OPPOSITE = (2, 3, 0, 1)
PIPES = {
    '|': {0, 2},
    '-': {1, 3},
    'F': {2, 3},
    '7': {1, 2},
    'L': {0, 3},
    'J': {0, 1},
}
TIMES = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
WITH_EDGE = [{pipe for pipe in PIPES if d in PIPES[pipe]} for d in range(4)]

input = Path("input.txt").read_text()


def calculate_time(grid):
    return sum(
        TIMES[tile] * (1 + i + 1000 * j)
        for i, row in enumerate(grid)
        for j, tile in enumerate(row)
        if tile in TIMES
    )


def part_one(input: str):
    grid = [list(line) for line in input.splitlines() if line]
    m, n = len(grid), len(grid[0])

    while True:
        changed = False
        for i in range(m):
            for j in range(n):
                if grid[i][j] != '.':
                    continue
                possible, required = set(), set()
                for d, (di, dj) in enumerate(DIRECTIONS):
                    ii, jj = i + di, j + dj
                    if not (0 <= ii < m and 0 <= jj < n):
                        continue
                    neighbor = grid[ii][jj]
                    if neighbor == '.' or OPPOSITE[d] in PIPES.get(neighbor, set()):
                        possible.add(d)
                    if OPPOSITE[d] in PIPES.get(neighbor, set()):
                        required.add(d)
                candidates = [
                    pipe for pipe, edges in PIPES.items()
                    if required <= edges <= possible
                ]
                if len(candidates) == 1:
                    grid[i][j] = candidates[0]
                    changed = True
        if not changed:
            break

    return calculate_time(grid)


# Claudio helped me here. My solution was too slow and I didn't know how to fix it. He suggested using backtracking and constraint propagation, which is a much better approach.
def part_two(input: str) -> int:
    grid = [list(line) for line in input.splitlines() if line]
    # Each domain is the set of pipe shapes still possible at that cell.
    domains = {}
    for i, row in enumerate(grid):
        for j, tile in enumerate(row):
            if tile == '#':
                continue
            if tile == '.':
                domains[(i, j)] = set(PIPES)
            else:
                domains[(i, j)] = {tile}
    cells = list(domains)
    neighbors = {}
    for cell in domains:
        i, j = cell
        neighbors[cell] = [
            (i + di, j + dj) if (i + di, j + dj) in domains else None
            for di, dj in DIRECTIONS
        ]
        # A pipe cannot point off the board or into an obstruction.
        for d, neighbor in enumerate(neighbors[cell]):
            if neighbor is None:
                domains[cell] -= WITH_EDGE[d]

    changes = []  # Previous domains, so a failed guess can be undone.

    def propagate(queue):
        # Keep neighboring edges in agreement until nothing else changes.
        while queue:
            cell = queue.pop()
            options = domains[cell]
            for d, neighbor in enumerate(neighbors[cell]):
                if neighbor is None:
                    continue
                # If every shape connects here, the neighbor must connect back.
                if options <= WITH_EDGE[d]:
                    remaining = domains[neighbor] & WITH_EDGE[OPPOSITE[d]]
                # If no shape connects here, the neighbor cannot connect back.
                elif options.isdisjoint(WITH_EDGE[d]):
                    remaining = domains[neighbor] - WITH_EDGE[OPPOSITE[d]]
                else:
                    continue
                # No remaining shape means this guess cannot work.
                if not remaining:
                    return False
                if remaining != domains[neighbor]:
                    changes.append((neighbor, domains[neighbor]))
                    domains[neighbor] = remaining
                    queue.append(neighbor)
        return True

    def connected():
        # Even with all still-possible edges, disconnected cells cannot form one loop.
        seen = {cells[0]}
        queue = [cells[0]]
        for cell in queue:
            for d, neighbor in enumerate(neighbors[cell]):
                if (neighbor is not None and neighbor not in seen and
                        not domains[cell].isdisjoint(WITH_EDGE[d])):
                    seen.add(neighbor)
                    queue.append(neighbor)
        return len(seen) == len(cells)

    def search():
        if not connected():
            return False
        # Try the most constrained cell first to reduce the number of guesses.
        cell = min(
            (cell for cell in cells if len(domains[cell]) > 1),
            key=lambda cell: len(domains[cell]),
            default=None,
        )
        if cell is None:
            # Every cell has two matching edges, and all cells are connected.
            return True
        for pipe in sorted(domains[cell]):
            # Remember the rollback point, then try one shape and its consequences.
            mark = len(changes)
            changes.append((cell, domains[cell]))
            domains[cell] = {pipe}
            if propagate([cell]) and search():
                return True
            # This choice failed: restore every domain changed since the guess.
            while len(changes) > mark:
                changed, old_options = changes.pop()
                domains[changed] = old_options
        return False

    # Apply the known tiles first, then resolve the remaining choices.
    propagate(cells.copy())
    search()

    for (i, j), options in domains.items():
        grid[i][j] = next(iter(options))
    return calculate_time(grid)


test_one = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""
test_two = """
"""
print(part_one(test_one))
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
