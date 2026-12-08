"""Q1: Visit every connected node.
DFS follows one path as far as it can, then comes back.
BFS visits nearby nodes first using a queue.
"""
from collections import deque


def dfs(graph, node, visited=None):
    if visited is None:
        visited = set()
    visited.add(node)
    print(node, end=" ")
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)


def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        print(node, end=" ")
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)


if __name__ == "__main__":
    graph = {
        'A': ['B', 'C'], 'B': ['A', 'D', 'E'],
        'C': ['A', 'F'], 'D': ['B'], 'E': ['B'], 'F': ['C']
    }
    print("DFS:", end=" ")
    dfs(graph, 'A')
    print("\nBFS:", end=" ")
    bfs(graph, 'A')
    print()
