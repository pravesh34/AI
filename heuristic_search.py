"""Q5: Find a path using A*, IDA*, and RBFS.
For each node, g is the cost already paid and h estimates the cost left.
The search uses f = g + h. Every node needs edges and an h value.
Positive costs and an admissible h allow optimal paths.
"""
import heapq

INF = float('inf')


def astar(graph, h, start, goal):
    queue = [(h[start], 0, start, [start])]
    best = {start: 0}
    while queue:
        f, cost, node, path = heapq.heappop(queue)
        if cost != best[node]:
            continue
        if node == goal:
            return path, cost
        for neighbor, weight in graph[node]:
            new_cost = cost + weight
            if new_cost < best.get(neighbor, INF):
                best[neighbor] = new_cost
                heapq.heappush(queue, (new_cost + h[neighbor], new_cost,
                                      neighbor, path + [neighbor]))
    return None, INF


def ida_search(graph, h, path, goal, cost, bound):
    node = path[-1]
    f = cost + h[node]
    if f > bound:
        return None, f
    if node == goal:
        return path, cost
    next_bound = INF
    for neighbor, weight in graph[node]:
        if neighbor not in path:
            result, value = ida_search(graph, h, path + [neighbor], goal,
                                       cost + weight, bound)
            if result is not None:
                return result, value
            next_bound = min(next_bound, value)
    return None, next_bound


def idastar(graph, h, start, goal):
    bound = h[start]
    while bound != INF:
        path, value = ida_search(graph, h, [start], goal, 0, bound)
        if path is not None:
            return path, value
        bound = value
    return None, INF


def rbfs_search(graph, h, path, goal, cost, node_f, limit):
    node = path[-1]
    if node == goal:
        return path, cost, node_f
    successors = []
    for neighbor, weight in graph[node]:
        if neighbor not in path:
            g = cost + weight
            f = max(g + h[neighbor], node_f)
            successors.append([f, g, path + [neighbor]])
    if not successors:
        return None, INF, INF
    while True:
        successors.sort(key=lambda item: item[0])
        best = successors[0]
        if best[0] == INF or best[0] > limit:
            return None, INF, best[0]
        alternative = successors[1][0] if len(successors) > 1 else INF
        result, result_cost, new_f = rbfs_search(
            graph, h, best[2], goal, best[1], best[0], min(limit, alternative))
        best[0] = new_f  # Remember the best estimate of this subtree.
        if result is not None:
            return result, result_cost, new_f


def rbfs(graph, h, start, goal):
    path, cost, f = rbfs_search(graph, h, [start], goal, 0, h[start], INF)
    return path, cost


if __name__ == "__main__":
    graph = {
        'A': [('B', 1), ('C', 4)],
        'B': [('D', 2), ('G', 7)],
        'C': [('G', 5)], 'D': [('G', 3)], 'G': []
    }
    h = {'A': 6, 'B': 5, 'C': 5, 'D': 3, 'G': 0}
    for search in [astar, idastar, rbfs]:
        path, cost = search(graph, h, 'A', 'G')
        print(search.__name__, "Path:", path, "Cost:", cost)
