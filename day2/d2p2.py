from collections import defaultdict



def max_distance(instructions):
    repeated = 'roygbv'
    # colour_to_index = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    dist = 0
    curr_letter = 'r'
    cnt = defaultdict(int)

    for move in instructions:
        cnt[move] += 1

    for _ in range(len(instructions)):
        for idx, letter in enumerate(generate_furthest_str(curr_letter)):
            if cnt[letter] > 0:
                cnt[letter] -= 1
                dist += (6 - idx)
                curr_letter = letter
                break

    print(dist)

def generate_furthest_str(letter):
    default = 'roygbv'
    # print(default[default.find(letter)::-1])
    # print(default[:default.find(letter):-1])
    return default[default.find(letter)::-1] + default[:default.find(letter):-1]

with open("input.txt") as f:
    instructions = f.readline()
    print(instructions)
    max_distance(instructions)

# print(generate_furthest_str('r'))
# print(generate_furthest_str('g'))

