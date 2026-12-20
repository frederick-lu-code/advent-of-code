import sys
from collections import deque
from math import prod


def bfs(grid, r, c):
    """Steps from (r, c) to the nearest shelter."""
    queue = deque([(r, c, 0)])
    seen = {(r, c)}
    while queue:
        r, c, dist = queue.popleft()
        if grid[r][c] == "S":
            return dist
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if grid[nr][nc] != "#" and (nr, nc) not in seen:
                seen.add((nr, nc))
                queue.append((nr, nc, dist + 1))


def solve(text):
    # Each robot is walled off with exactly one shelter, so no assignment is needed.
    regions = [region.split("\n") for region in text.strip().split("\n\n")]
    return prod(
        sum(bfs(grid, r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "@")
        for grid in regions
    )


if __name__ == "__main__":
    print(solve(open(sys.argv[1] if len(sys.argv) > 1 else "day10/input.txt").read()))
