def parse_input(filename):
    matrix = []
    with open(filename) as file:
        for line in file:
            matrix.append(line.strip())

    return matrix

def is_square(row, col, matrix, side_length):
    rows = len(matrix)
    cols = len(matrix[0])
    def is_in_bounds(r, c):
        return r >= 0 and r < rows and c >= 0 and c < cols

    offsets = [(0, 0), (1, 0), (0, 1), (1, 1)]
    for row_offset, col_offset in offsets:
        row_to_check = row + row_offset * side_length
        col_to_check = col + col_offset * side_length
        if not is_in_bounds(row_to_check, col_to_check) or matrix[row_to_check][col_to_check] != '#':
            return False

    return True

def solve():
    matrix = parse_input("input.txt")
    ans = 0
    for row in range(len(matrix)):
        for col, letter in enumerate(matrix[row]):
            # check as top-left corner
            for side_length in range(1, min(len(matrix), len(matrix[0]))):
                ans += is_square(row, col, matrix, side_length)
    print(ans)

if __name__ == "__main__":
    solve()

            