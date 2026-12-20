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


def neighbour(pos, d):
    (r, c), (dr, dc) = pos, STEP[d]
    return r + dr, c + dc


def deduce(cands, start=None):
    """Tile-by-tile elimination (part 1), in place. Returns False on a contradiction.
    Only rechecks tiles whose neighbours changed, starting from `start` (default: all)."""
    def could_connect_back(pos, d):
        nb_options = cands.get(neighbour(pos, d))
        if nb_options is None:              # off the board, or a '#'
            return {False}
        return {OPPOSITE[d] in SHAPES[s] for s in nb_options}

    todo = set(cands) if start is None else {p for p in start if p in cands}
    while todo:
        pos = todo.pop()
        options = cands[pos]
        keep = {s for s in options
                if all((d in SHAPES[s]) in could_connect_back(pos, d) for d in STEP)}
        if not keep:
            return False
        if keep != options:
            options &= keep
            todo.update(n for d in STEP if (n := neighbour(pos, d)) in cands)
    return True


def closes_loop_early(cands):
    """Union-find over the edges we know are used. Any loop that closes
    must contain every tile, otherwise the board can't be one big loop."""
    parent = {pos: pos for pos in cands}
    size = {pos: 1 for pos in cands}

    def find(p):
        while parent[p] != p:
            parent[p] = parent[parent[p]]
            p = parent[p]
        return p

    closers = []
    for pos, options in cands.items():
        for d in 'DR':                      # each edge once: from its top/left tile
            if all(d in SHAPES[s] for s in options):
                a, b = find(pos), find(neighbour(pos, d))
                if a == b:
                    closers.append(pos)     # this edge closed a loop
                else:
                    if size[a] < size[b]:
                        a, b = b, a
                    parent[b] = a
                    size[a] += size[b]

    return any(size[find(p)] < len(cands) for p in closers)


def copy(cands):
    return {pos: set(options) for pos, options in cands.items()}


def solve(cands, changed=None):
    """Trial and error: deduce, reject early loops, guess, recurse on a copy."""
    if not deduce(cands, changed) or closes_loop_early(cands):
        return None
    undecided = [pos for pos, options in cands.items() if len(options) > 1]
    if not undecided:
        return {pos: next(iter(options)) for pos, options in cands.items()}

    pos = min(undecided, key=lambda p: len(cands[p]))   # fewest choices first
    for shape in cands[pos]:
        guess = copy(cands)
        guess[pos] = {shape}
        solution = solve(guess, changed=[pos, *(neighbour(pos, d) for d in STEP)])
        if solution:
            return solution
    return None


def print_time(shapes):
    return sum(COST[shape] * (1 + r + 1000 * c)
               for (r, c), shape in shapes.items())


if __name__ == '__main__':
    sys.setrecursionlimit(100_000)
    cands = parse(sys.argv[1] if len(sys.argv) > 1 else 'input.txt')
    print(print_time(solve(cands)))
