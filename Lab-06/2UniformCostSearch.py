import heapq

def uniform_cost_search(graph, start, goal):
    priority_queue = []
    heapq.heappush(priority_queue, (0, start, [start]))
    visited = set()

    while priority_queue:
        cost, node, path = heapq.heappop(priority_queue)

        if node == goal:
            return cost, path

        if node in visited:
            continue

        visited.add(node)

        for neighbor, weight in graph[node]:
            if neighbor not in visited:
                heapq.heappush(priority_queue, (cost + weight, neighbor, path + [neighbor]))

    return float('inf'), None


graph = {
    'A': [('B', 2), ('C', 3)],
    'B': [('D', 4), ('E', 2)],
    'C': [('F', 4)],
    'D': [('G', 2)],
    'E': [('G', 5)],
    'F': [('G', 1)],
    'G': []
}

start_node = 'A'
goal_node = 'G'

min_cost, optimal_path = uniform_cost_search(graph, start_node, goal_node)

print("Optimal Path:", optimal_path)
print("Minimum Cost:", min_cost)
