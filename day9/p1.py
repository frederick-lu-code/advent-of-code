import sys

SHAPES = {'|': 'UD', '-': 'LR', 'F': 'DR', '7': 'DL', 'L': 'UR', 'J': 'UL'}
COST = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
STEP = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}
OPPOSITE = {'U': 'D', 'D': 'U', 'L': 'R', 'R': 'L'}


def parse(path):
    with open(path) as f:
        grid = f.read().split()
    return {(r, c): set(SHAPES) if ch == '.' else {ch}
            for r, row in enumerate(grid)
            for c, ch in enumerate(row) if ch != '#'}


def deduce(cands):
    """Tile-by-tile elimination, in place. Returns False on a contradiction."""
    def could_connect_back(r, c, d):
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
                    options &= keep
                    changed = True
            if not options:
                return False
    return True


def copy(cands):
    return {pos: set(options) for pos, options in cands.items()}


def find_solution(cands):
    """Trial and error: guess a shape, deduce, back up if it breaks.
    Returns one full solution {pos: shape}, or None if there is none."""
    cands = copy(cands)
    if not deduce(cands):
        return None
    undecided = [pos for pos, options in cands.items() if len(options) > 1]
    if not undecided:
        return {pos: next(iter(options)) for pos, options in cands.items()}

    pos = min(undecided, key=lambda p: len(cands[p]))   # fewest choices first
    for shape in cands[pos]:
        guess = copy(cands)
        guess[pos] = {shape}
        solution = find_solution(guess)
        if solution:
            return solution
    return None


def forced_shapes(cands):
    """A tile is forced if it has the same shape in every valid solution.
    Returns {pos: shape} for every forced tile."""
    cands = copy(cands)
    deduce(cands)
    seen = {pos: set() for pos in cands}     # shapes seen in some solution

    def record(solution):
        for pos, shape in solution.items():
            seen[pos].add(shape)

    record(find_solution(cands))
    for pos, options in cands.items():
        for shape in options - seen[pos]:    # untried alternatives only
            guess = copy(cands)
            guess[pos] = {shape}
            solution = find_solution(guess)
            if solution:
                record(solution)

    return {pos: next(iter(shapes))
            for pos, shapes in seen.items() if len(shapes) == 1}


def print_time(shapes):
    return sum(COST[shape] * (1 + r + 1000 * c)
               for (r, c), shape in shapes.items())


if __name__ == '__main__':
    sys.setrecursionlimit(100_000)
    cands = parse(sys.argv[1] if len(sys.argv) > 1 else 'input.txt')

    deduced = copy(cands)
    deduce(deduced)
    print('tile-by-tile:    ',
          print_time({p: next(iter(o)) for p, o in deduced.items() if len(o) == 1}))
    print('trial and error: ', print_time(forced_shapes(cands)))
