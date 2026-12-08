def parse_barcodes():
    barcodes = []
    with open("input.txt") as file:
        for line in file:
            barcodes.append(line.strip())
    return barcodes

def min_instructions(barcode):
    """
    idea: try instructions of len 1 up to len of the barcode. for each length of the barcode, we look at 
    all non-? characters to ascertain the required characters at each position in the barcode. if any of the positions
    have more than one required character then this is impossible. else it is possible!

    time complexity: O(number of barcodes) * (max length of barcode)^2
    """
    for instruction_len in range(1, len(barcode) + 1):
        required_characters = [set() for _ in range(instruction_len)]
        possible = True
        for idx, letter in enumerate(barcode):
            if letter != '?':
                required_characters[idx % instruction_len].add(letter)
                if len(required_characters[idx % instruction_len]) > 1:
                    possible = False
                    break

        if possible:
            return instruction_len

    return len(barcode)    

def solve():
    barcodes = parse_barcodes()
    ans = 0
    for barcode in barcodes:
        ans += min_instructions(barcode)

    print(ans)

solve()