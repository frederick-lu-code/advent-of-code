import sys
from collections import deque
from heapq import heappop, heappush

# side -> (row step, col step, side of the neighbouring room you arrive at)
STEP = {"N": (-1, 0, "S"), "S": (1, 0, "N"), "E": (0, 1, "W"), "W": (0, -1, "E")}


def parse(text):
    """name -> (recursive layout, mundane map)"""
    rooms = {}
    for block in text.split("Room ")[1:]:
        name, *rows = block.split()
        rooms[name[1]] = rows[:len(rows) // 2], rows[len(rows) // 2:]
    return rooms


def middles(n):
    """Position of the middle square on each side of an n x n grid."""
    return {"N": (0, n // 2), "S": (n - 1, n // 2), "W": (n // 2, 0), "E": (n // 2, n - 1)}


def mundane_doors(tiles):
    """side -> {other side: steps} for a room of walls and floors (BFS)."""
    doors = middles(len(tiles))
    table = {}
    for side, start in doors.items():
        steps = {start: 0}
        queue = deque([start])
        while queue:
            r, c = queue.popleft()
            for dr, dc, _ in STEP.values():
                new = r + dr, c + dc
                if new not in steps and all(0 <= x < len(tiles) for x in new) and tiles[new[0]][new[1]] == ".":
                    steps[new] = steps[r, c] + 1
                    queue.append(new)
        table[side] = {out: steps[pos] for out, pos in doors.items() if out != side and pos in steps}
    return table


def recursive_doors(layout, dist):
    """side -> {other side: steps} for a room made of sub-rooms, whose own tables are in dist (Dijkstra).

    Only middle doors are considered: in this puzzle's inputs no other edge opening leads anywhere.
    """
    doors = {side: (r, c, side) for side, (r, c) in middles(len(layout)).items()}
    table = {}
    for side, start in doors.items():
        steps = {}
        queue = [(0, start)]
        while queue:
            g, node = heappop(queue)
            if node in steps:
                continue
            steps[node] = g
            r, c, at = node
            for out, cost in dist[layout[r][c]][at].items():  # cross this sub-room
                heappush(queue, (g + cost, (r, c, out)))
            dr, dc, arrive = STEP[at]  # step through the door
            if 0 <= r + dr < len(layout) and 0 <= c + dc < len(layout):
                heappush(queue, (g + 1, (r + dr, c + dc, arrive)))
        table[side] = {out: steps[node] for out, node in doors.items() if out != side and node in steps}
    return table


def solve(text, expansions=8):
    rooms = parse(text)
    dist = {name: mundane_doors(tiles) for name, (_, tiles) in rooms.items()}
    for _ in range(expansions + 1):  # + 1 for the initial recursive room T
        dist = {name: recursive_doors(layout, dist) for name, (layout, _) in rooms.items()}
    return dist["T"]["W"]["E"]


if __name__ == "__main__":
    print(solve(open(sys.argv[1] if len(sys.argv) > 1 else "day12/input.txt").read()))
