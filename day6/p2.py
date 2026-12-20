from math import sqrt
from collections import deque
from collections import defaultdict

def create_adj_list():
    graph = defaultdict(list)
    with open("input.txt") as file:
        for line in file:
            source, dests = line.strip().split("-")
            source = int(source)
            dests = [int(dest) for dest in dests.split(",")]
            graph[source].extend(dests)
            for dest in dests:
                graph[dest].append(source)

    return graph

graph = create_adj_list()

def bfs(source):
    visited = set()
    q = deque([(source, -1)])
    dist = {-1: -1}
    while q:
        curr, pred = q.popleft()
        if curr in visited:
            continue
        visited.add(curr)
        dist[curr] = dist[pred] + 1
        for neighbour in graph[curr]:
            if neighbour not in visited:
                q.append((neighbour, curr))

    return dist

# takes in adj list:
def find_orientation():
    cells = len(graph)
    n = int(sqrt(cells))
    corners = []
    for cell, neighbours in graph.items():
        if len(neighbours) == 2:
            corners.append(cell)

    assert(len(corners) == 4)
    assert(n ** 2 == cells)

    anchor = corners[0]
    dist = bfs(anchor)
    opposite_corners = []

    for i in range(1, 4):
        if dist[corners[i]] == 2 * n - 2:
            opposite_corners.append((corners[0], corners[i]))
            opposite_corners.append(tuple(corners[v] for v in (set([j for j in range(4)]).difference([0, i]))))
        else:
            assert(dist[corners[i]] == n - 1)

    def is_valid_orientation(tl_cell, tr_cell, bl_cell, br_cell):
        cell_coordinates = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
        dist_from_tl = bfs(tl_cell)
        dist_from_tr = bfs(tr_cell)
        dist_from_bl = bfs(bl_cell)
        # dist_from_br = bfs(br_cell)
        implied_tl_rows = []
        for cell, coordinate in cell_coordinates.items():
            vertical_dist = dist_from_tl[cell] + dist_from_tr[cell] - (n - 1)
            if vertical_dist % 2:
                print("returning from odd vertical distance")
                return False
            implied_tl_rows.append(coordinate[0] - vertical_dist // 2)
        if len(set(implied_tl_rows)) > 1:
            print(implied_tl_rows)
            return False
        else:
            print(implied_tl_rows, "correct rows")

        print("checking cols")
        implied_tl_cols = []
        for cell, coordinate in cell_coordinates.items():
            horizontal_dist = dist_from_tl[cell] + dist_from_bl[cell] - (n - 1)
            if horizontal_dist % 2:
                print("returning from odd horizontal distance")
                return False
            implied_tl_cols.append(coordinate[1] - horizontal_dist // 2)
        if len(set(implied_tl_cols)) > 1:
            print(implied_tl_cols)
            return False
        else:
            print(implied_tl_cols)

        return (implied_tl_rows[0], implied_tl_cols[0])

    cnt = 0
    for i in range(2):
        for j in range(2):
            for k in range(2):
                top_left = opposite_corners[i][k]
                bottom_right = opposite_corners[i][1 - k]
                top_right = opposite_corners[1 - i][j]
                bottom_left = opposite_corners[1 - i][1 - j]
                tl_coords = is_valid_orientation(top_left, top_right, bottom_left, bottom_right)
                if tl_coords:
                    print(tl_coords)
                    return (top_left, top_right, bottom_left, bottom_right, tl_coords[0], tl_coords[1])

    print(cnt)

def find_coordinates(orientation, cell):
    top_left, top_right, bottom_left, bottom_right, tl_row, tl_col = orientation
    manhattan_dist_from_tl = bfs(top_left)[cell]
    manhattan_dist_from_tr = bfs(top_right)[cell]
    print(manhattan_dist_from_tl, manhattan_dist_from_tr)

def solve():
    find_coordinates(find_orientation(), 2026)

solve()





