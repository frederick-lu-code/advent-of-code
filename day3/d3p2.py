def parse_input(filename):
    matrix = []
    with open(filename) as file:
        for line in file:
            matrix.append(line.strip())

    return matrix

def count_squares_anchored_at(row, col, matrix, side_length):
    rows = len(matrix)
    cols = len(matrix[0])
    
    def is_in_bounds(r, c):
        return r >= 0 and r < rows and c >= 0 and c < cols

    offsets = [(0, 1), (1, 0), (-1, 0), (0, -1)]
    corners = [(row, col), (row, col + side_length), (row + side_length, col), (row + side_length, col + side_length)]
    squares = 0

    for rotation in range(side_length):
        squares += 1
        for offset, corner in zip(offsets, corners):
            new_corner = (corner[0] + offset[0] * rotation, corner[1] + offset[1] * rotation)
            if not is_in_bounds(new_corner[0], new_corner[1]) or matrix[new_corner[0]][new_corner[1]] != '#':
                squares -= 1
                break
    return squares

def solve():
    matrix = parse_input("input.txt")
    ans = 0
    for row in range(len(matrix)):
        for col, letter in enumerate(matrix[row]):
            # check as top-left corner
            for side_length in range(1, min(len(matrix), len(matrix[0]))):
                ans += count_squares_anchored_at(row, col, matrix, side_length)
    print(ans)

if __name__ == "__main__":
    solve()

# for a square of side length 2:

"""
.


"""