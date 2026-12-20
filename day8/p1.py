def parse_input():
    with open("input.txt") as f:
        seed_line, start_line, length_line = f.readlines()
        seed = seed_line.split(":")[1].strip()
        start = int(start_line.split(":")[1])
        length = int(length_line.split(":")[1])

    return seed, start, length

def solve():
    seed, start, pass_len = parse_input()
    # seed, start, pass_len = "abcde", 60, 8
    # print(seed, start, pass_len)
    start += 100000000000000
    prev = seed
    n = 1
    while len(prev) < start + pass_len - 1:
        curr = prev + prev[n-1:2*n-1][::-1]
        # print(curr)
        prev = curr
        n += 1

    print(len(prev))
    return prev[start - 1:start + pass_len - 1]

print(solve())
    