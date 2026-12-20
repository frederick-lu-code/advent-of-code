import sys

SHAPES = {'|': 'UD', '-': 'LR', 'F': 'DR', '7': 'DL', 'L': 'UR', 'J': 'UL'}
COST = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
STEP = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}
OPPOSITE = {'U': 'D', 'D': 'U', 'L': 'R', 'R': 'L'}


def deduce(grid):
    # Every non-obstruction tile gets a set of shapes it could still be.
    cands = {(r, c): set(SHAPES) if ch == '.' else {ch}
             for r, row in enumerate(grid)
             for c, ch in enumerate(row) if ch != '#'}

    def could_connect_back(r, c, d):
        """Which answers are still possible to 'does the neighbour in direction d connect to me?'"""
        dr, dc = STEP[d]
        nb_options = cands.get((r + dr, c + dc))
        if nb_options is None:              # off the board, or a '#'
            return {False}
        return {OPPOSITE[d] in SHAPES[s] for s in nb_options}

    changed = True
    while changed:
        changed = False
        for (r, c), options in cands.items():
            for d in STEP:
                allowed = could_connect_back(r, c, d)
                keep = {s for s in options if (d in SHAPES[s]) in allowed}
                if keep != options:
                    options &= keep          # shrink in place
                    changed = True
    return cands


def print_time(cands):
    return sum(COST[shape] * (1 + r + 1000 * c)
               for (r, c), options in cands.items() if len(options) == 1
               for shape in options)


if __name__ == '__main__':
    with open(sys.argv[1] if len(sys.argv) > 1 else 'input.txt') as f:
        grid = f.read().split()
    print(print_time(deduce(grid)))
