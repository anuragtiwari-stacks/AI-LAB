import heapq

# ================= GOAL STATE =================
GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

# ================= HEURISTIC H1 =================
# Number of misplaced tiles
def h1_misplaced_tiles(state):
    count = 0
    for i in range(9):
        if state[i] != 0 and state[i] != GOAL[i]:
            count += 1
    return count

# ================= HEURISTIC H2 =================
# Sum of Manhattan distances
def h2_manhattan_distance(state):
    distance = 0
    for i in range(9):
        if state[i] != 0:
            goal_index = GOAL.index(state[i])
            distance += abs(i // 3 - goal_index // 3) + abs(i % 3 - goal_index % 3)
    return distance

# ================= NEIGHBOR STATES =================
def get_neighbors(state):
    neighbors = []
    zero_index = state.index(0)
    x, y = zero_index // 3, zero_index % 3

    moves = [(1,0), (-1,0), (0,1), (0,-1)]

    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            new_index = nx * 3 + ny
            new_state = list(state)
            new_state[zero_index], new_state[new_index] = new_state[new_index], new_state[zero_index]
            neighbors.append(tuple(new_state))

    return neighbors

# ================= A* SEARCH =================
def astar(start, heuristic):
    pq = []
    heapq.heappush(pq, (heuristic(start), 0, start))
    parent = {start: None}
    g_cost = {start: 0}
    nodes_explored = 0

    while pq:
        f, g, state = heapq.heappop(pq)
        nodes_explored += 1

        if state == GOAL:
            path = []
            while state is not None:
                path.append(state)
                state = parent[state]
            return path[::-1], nodes_explored

        for neighbor in get_neighbors(state):
            new_g = g + 1
            if neighbor not in g_cost or new_g < g_cost[neighbor]:
                g_cost[neighbor] = new_g
                f_cost = new_g + heuristic(neighbor)
                parent[neighbor] = state
                heapq.heappush(pq, (f_cost, new_g, neighbor))

    return None, nodes_explored

# ================= PRINT PUZZLE =================
def print_state(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()

# ================= MAIN =================
if __name__ == "__main__":

    start_state = (1, 2, 3,
                   4, 0, 6,
                   7, 5, 8)

    print("Initial State:")
    print_state(start_state)

    # -------- A* with H1 --------
    path1, nodes1 = astar(start_state, h1_misplaced_tiles)
    print("A* using H1 (Misplaced Tiles)")
    print("Solution Depth:", len(path1) - 1)
    print("Nodes Explored:", nodes1)
    print()

    # -------- A* with H2 --------
    path2, nodes2 = astar(start_state, h2_manhattan_distance)
    print("A* using H2 (Manhattan Distance)")
    print("Solution Depth:", len(path2) - 1)
    print("Nodes Explored:", nodes2)
    print()

    print("Solution Path (Using Manhattan Distance):")
    for state in path2:
        print_state(state)
