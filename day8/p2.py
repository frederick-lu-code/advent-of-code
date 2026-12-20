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
    start += int(1e14 - 1) # zero-index
    def find_char_at(idx):
        if idx < len(seed):
            return seed[idx]

        cutoff_indices = [len(seed) - 1]
        n = 1
        while cutoff_indices[-1] + n < idx:
            cutoff_indices.append(cutoff_indices[-1] + n)
            n += 1

        curr_idx = idx
        cutoff_idx = 1
        # print(cutoff_indices)
        while curr_idx >= len(seed):
            while cutoff_indices[-cutoff_idx] >= curr_idx:
                n -= 1
                cutoff_idx += 1
            # print(f"n: {n}, curr_idx: {curr_idx}, cutoff used: {cutoff_indices[-cutoff_idx]}")
            curr_idx = 2 * n - 1 + cutoff_indices[-cutoff_idx] - curr_idx
            # print(curr_idx)
            # print(cutoff_idx)
            
        return seed[curr_idx]

    ans = []
    # print(find_char_at(start + 1))
    for i in range(pass_len):
        ans.append(find_char_at(start + i))

    return "".join(ans)


print(solve())
    