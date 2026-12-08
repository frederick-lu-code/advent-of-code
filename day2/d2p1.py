def find_distance(instructions):
    colour_to_index = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    dist = 0
    curr_index = 0
    for move in instructions:
        if colour_to_index[move] > curr_index:
            dist += (colour_to_index[move] - curr_index)
        else:
            dist += (colour_to_index[move] - curr_index + 6)
        curr_index = colour_to_index[move]

    print(dist)

with open("input.txt") as f:
    instructions = f.readline()
    find_distance(instructions)