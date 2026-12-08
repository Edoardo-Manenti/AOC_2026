import timeit
from math import ceil, sqrt
# from collections import Counter
# from functools import reduce


input = open("input.txt", "r").read()


def part_one(input: str) -> int:
    rows = input.strip().splitlines()
    seed = rows[0].strip().split(' ')[1]
    start = int(rows[1].strip().split(' ')[2])
    length = int(rows[2].strip().split(' ')[2])

    str = seed
    step = 1
    while len(str) < start + length:
        str += str[step-1:2*step-1][::-1]
        step += 1
    return str[start-1:start-1+length]


"""
Observations on the series:
1) the total length of the string after n steps is :
  ` total_length(seed, n) = len(seed) + n * (n+1) // 2 `
2) from the formula above it can be derived the formula to calculate
  the step that added the i-th letter:
  ` ceil((-1 + sqrt(1 + 8*(i - len(seed)))) / 2) `
3) At the step n the algorithm adds n letters to the end

Dry Run:
1) With OBS.2 we can calculate that the step that added the 25th letter
 was the step 6.
2) With OBS.1 we can calculate the total_length, i.e. the total length
of the string at step 6 (26)
3) The algorithm each step copies the substring(step-1:2*step-1) reverses it
 and appends it at the end: so we know that the last step letters form an
 anagram with the substruing(step-1:2*step.1).
4) So string[step] == string[total_length-1],
 string[step+1] == string[total_length-2],
 etc.
5) Se we calculate from_end, i.e. how many letters from the end is the ith:
 from_end = total_length - i
 (in our example, from_end = 1)
6) From step 4 we know that the i-th letter is the same as the jth letter,
 where j = (step-2 + from_end).
7) If j is less than len(seed) then return seed[j] else repeat from step 1
 with i = j

Imagine we want to find the 25th (i) letter (from zero):

seed = abcde

string = abcde acbed ccaed ebcae cdebc a
step = 6
total_length = len(seed) + 6*7/2 = 26
from_end = total_length - i = 26 - 25 = 1
j = step - 2 + from_end = 6 - 2 + 1 = 5
---

string = abcde a
               ^
step = 1
total_length = len(seed) + step*(step+1)/2 = 6
from_end = total_length - i = 6 - 5 = 1
j = 1 - 2 + 1 = 0
---

abcde
^
i < len(seed) -> return seed[i] = a
"""


def part_two(input: str) -> int:
    OFFSET = 100000000000000
    rows = input.strip().splitlines()
    seed = rows[0].strip().split(' ')[1]
    start = int(rows[1].strip().split(' ')[2]) + OFFSET
    length = int(rows[2].strip().split(' ')[2])

    def which_step(i, seed_length):
        return ceil((-1 + sqrt(1 + 8*(i - seed_length + 1))) / 2)

    def find(seed, i):
        if i < len(seed):
            return seed[i]
        step = which_step(i, len(seed))
        total_length = len(seed) + (step * (step + 1)) // 2
        from_end = total_length - i
        return find(seed, step + from_end - 2)

    ans = ""
    for i in range(length):
        ans += (find(seed, start-1 + i))
    return ans


test_one = """Seed: abcde
Password start: 60
Password length: 8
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
