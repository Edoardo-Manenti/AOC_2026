import timeit
# from collections import Counter
# from functools import reduce


input = open("input.txt", "r").read()


def part_one(input: str) -> int:
    progs = input.splitlines()
    ans = 0

    for p in progs:
        for i in range(1, len(p)+1):
            exp = list(p[:i])
            match = True
            for j in range(len(p)):
                if p[j] != "?":
                    if exp[j % i] == "?":
                        exp[j % i] = p[j]
                    else:
                        if exp[j % i] != p[j]:
                            match = False
                            break
            if match:
                ans += i
                break
    return ans


def part_two(input: str) -> int:
    return part_one(input.replace('\n', ''))


test_one = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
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
