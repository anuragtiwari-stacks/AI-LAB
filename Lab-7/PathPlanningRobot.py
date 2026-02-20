import heapq
import math
import matplotlib.pyplot as plt
from collections import deque

# ---------------- GRID ----------------
grid = [
    [0, 0, 0, 0],
    [1, 1, 0, 1],
    [0, 0, 0, 0],
    [0, 1, 1, 0]
]

start = (0, 0)
goal = (3, 3)

# ------------- HEURISTICS -------------
def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def euclidean(a, b):
    return math.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)

# ----------- COMMON PLOT --------------
def plot_path(path, title):
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == 1:
                plt.scatter(j, -i, c='black')
    if path:
        x = [p[1] for p in path]
        y = [-p[0] for p in path]
        plt.plot(x, y, marker='o', c='red')
    plt.title(title)
    plt.show()

# -------------- BFS -------------------
def bfs():
    q = deque([start])
    parent = {start: None}
    moves = [(1,0),(-1,0),(0,1),(0,-1)]

    while q:
        node = q.popleft()
        if node == goal:
            break
        for dx, dy in moves:
            nx, ny = node[0]+dx, node[1]+dy
            if 0 <= nx < 4 and 0 <= ny < 4:
                if grid[nx][ny] == 0 and (nx, ny) not in parent:
                    parent[(nx, ny)] = node
                    q.append((nx, ny))

    path = []
    cur = goal
    while cur:
        path.append(cur)
        cur = parent.get(cur)
    return path[::-1]

# -------------- UCS -------------------
def ucs():
    pq = [(0, start)]
    parent = {start: None}
    cost = {start: 0}
    moves = [(1,0),(-1,0),(0,1),(0,-1)]

    while pq:
        g, node = heapq.heappop(pq)
        if node == goal:
            break
        for dx, dy in moves:
            nx, ny = node[0]+dx, node[1]+dy
            if 0 <= nx < 4 and 0 <= ny < 4 and grid[nx][ny] == 0:
                new_cost = g + 1
                if (nx, ny) not in cost or new_cost < cost[(nx, ny)]:
                    cost[(nx, ny)] = new_cost
                    parent[(nx, ny)] = node
                    heapq.heappush(pq, (new_cost, (nx, ny)))

    path = []
    cur = goal
    while cur:
        path.append(cur)
        cur = parent.get(cur)
    return path[::-1]

# --------------- A* -------------------
def astar(heuristic, diagonal=False):
    pq = [(0, start)]
    parent = {start: None}
    g_cost = {start: 0}

    if diagonal:
        moves = [(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)]
    else:
        moves = [(1,0),(-1,0),(0,1),(0,-1)]

    while pq:
        _, node = heapq.heappop(pq)
        if node == goal:
            break
        for dx, dy in moves:
            nx, ny = node[0]+dx, node[1]+dy
            if 0 <= nx < 4 and 0 <= ny < 4 and grid[nx][ny] == 0:
                new_g = g_cost[node] + 1
                if (nx, ny) not in g_cost or new_g < g_cost[(nx, ny)]:
                    g_cost[(nx, ny)] = new_g
                    f = new_g + heuristic((nx, ny), goal)
                    parent[(nx, ny)] = node
                    heapq.heappush(pq, (f, (nx, ny)))

    path = []
    cur = goal
    while cur:
        path.append(cur)
        cur = parent.get(cur)
    return path[::-1]

# ------------- RUN ALL ----------------
bfs_path = bfs()
ucs_path = ucs()
astar_manhattan = astar(manhattan)
astar_euclidean = astar(euclidean, diagonal=True)

plot_path(bfs_path, "BFS Path")
plot_path(ucs_path, "UCS Path")
plot_path(astar_manhattan, "A* Manhattan Path")
plot_path(astar_euclidean, "A* Euclidean Path")
