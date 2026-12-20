import sys
from collections import defaultdict
from heapq import heappop, heappush
from itertools import combinations, product
from math import inf, prod


def reachable(start, moves):
    tiles = [start]
    for t in tiles:  # grows as we iterate
        tiles += {m[t] for m in moves} - set(tiles)
    return tiles


def pair_table(tiles_a, tiles_b, goal, moves):
    """Fewest broadcast steps to goal from every position of two robots (BFS backwards from goal)."""
    came_from = defaultdict(list)
    for a, b in product(tiles_a, tiles_b):
        for m in moves:
            came_from[m[a], m[b]].append((a, b))
    dist = {goal: 0}
    queue = [goal]
    for state in queue:
        for prev in came_from[state]:
            if prev not in dist:
                dist[prev] = dist[state] + 1
                queue.append(prev)
    return dist


def solve_region(region):
    grid = {(r, c): ch for r, row in enumerate(region.split("\n")) for c, ch in enumerate(row) if ch != "#"}
    # One dict per direction: tile -> tile after that instruction (itself if blocked).
    moves = [{(r, c): (r + dr, c + dc) if (r + dr, c + dc) in grid else (r, c) for r, c in grid}
             for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    start = tuple(t for t in grid if grid[t] == "@")
    tiles = [reachable(t, moves) for t in start]
    goal = tuple(next(t for t in ts if grid[t] == "S") for ts in tiles)  # one shelter per robot

    # With only two robots the pair table is the whole problem, so skip it (h = 0).
    pairs = combinations(range(len(start)), 2) if len(start) > 2 else []
    tables = [(i, j, pair_table(tiles[i], tiles[j], (goal[i], goal[j]), moves)) for i, j in pairs]

    def h(state):
        """Lower bound on steps left: the slowest pair."""
        return max((table.get((state[i], state[j]), inf) for i, j, table in tables), default=0)

    best = {start: 0}
    queue = [(h(start), 0, start)]
    while queue:
        _, g, state = heappop(queue)
        if state == goal:
            return g
        if g > best[state]:
            continue  # already reached by a shorter route
        for m in moves:
            new = tuple([m[t] for t in state])
            if g + 1 < best.get(new, inf):
                best[new] = g + 1
                heappush(queue, (g + 1 + h(new), g + 1, new))


def solve(text):
    return prod(solve_region(region) for region in text.strip().split("\n\n"))


if __name__ == "__main__":
    print(solve(open(sys.argv[1] if len(sys.argv) > 1 else "day10/input.txt").read()))
