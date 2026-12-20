from math import sqrt
from collections import deque
from collections import defaultdict

def create_adj_list():
    graph = defaultdict(list)
    with open("input.txt") as file:
        for line in file:
            source, dests = line.strip().split("-")
            dests = dests.split(",")
            graph[source].extend(dests)
            for dest in dests:
                graph[dest].append(source)

    return graph

# takes in adj list:
def find_middle_of_square_graph(graph):
    cells = len(graph)
    n = sqrt(cells)
    corners = []
    for cell, neighbours in graph.items():
        if len(neighbours) == 2:
            corners.append(cell)

    assert(len(corners) == 4)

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

    middle_cell_candidates = set([cell for cell in graph.keys()])
    for corner in corners:
        dist = bfs(corner)
        curr_candidates = set()
        for cell, distance in dist.items():
            if distance == n - 1:
                curr_candidates.add(cell)
        middle_cell_candidates &= curr_candidates

    assert(len(middle_cell_candidates) == 1)
    return middle_cell_candidates.pop()

def solve():
    print(find_middle_of_square_graph(create_adj_list()))

solve()





