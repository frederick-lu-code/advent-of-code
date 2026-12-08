from typing import List

from collections import defaultdict

def solve(nums: List[int]):
    count = defaultdict(int)
    for num in nums:
        count[num] += 1

    l = []
    for num, cnt in count.items():
        l.append((cnt, num))

    l.sort(key=lambda x:(-x[0], x[1]))
    ans = 1
    for i in range(3):
        ans *= l[i][1]
    print(ans)

with open("input.txt") as f:
    nums = []
    for line in f:
        nums.append(int(line.strip()))

    solve(nums)


