"""Q4: Find a route from start to goal in two ways.
UCS finds the route with the lowest total cost (costs must be nonnegative).
IDDFS finds a route with the fewest edges, even if it costs more.
"""
import heapq


def ucs(graph, start, goal):
    # Each queue entry is (total cost, current node, path so far).
    queue = [(0, start, [start])]
    # Remember the cheapest cost found for each node.
    best = {start: 0}
    while queue:
        cost, node, path = heapq.heappop(queue)
        if cost != best[node]:
            continue
        if node == goal:
            return path, cost
        for neighbor, weight in graph[node]:
            new_cost = cost + weight
            if new_cost < best.get(neighbor, float('inf')):
                best[neighbor] = new_cost
                heapq.heappush(queue, (new_cost, neighbor, path + [neighbor]))
    return None, float('inf')


def dls(graph, node, goal, limit, path):
    # Search only as far as the number of edges in limit.
    if node == goal:
        return path
    if limit == 0:
        return None
    for neighbor, _weight in graph[node]:
        if neighbor not in path:
            result = dls(graph, neighbor, goal, limit - 1, path + [neighbor])
            if result is not None:
                return result
    return None


def iddfs(graph, start, goal):
    # Try paths with 0 edges, then 1 edge, then 2, and so on.
    for limit in range(len(graph)):
        path = dls(graph, start, goal, limit, [start])
        if path is not None:
            cost = 0
            for current, next_node in zip(path, path[1:]):
                cost += dict(graph[current])[next_node]
            return path, cost
    return None, float('inf')


if __name__ == "__main__":
    graph = {
        'A': [('B', 1), ('C', 4)],
        'B': [('D', 2)], 'C': [('G', 5)],
        'D': [('G', 3)], 'G': []
    }
    print("UCS (minimum cost):", ucs(graph, 'A', 'G'))
    print("IDDFS (fewest edges):", iddfs(graph, 'A', 'G'))
