from collections import deque
def astar(graph,heuristic,start,goal):
    pq=[(heuristic[start],0,start,[start])]
    visited=set()
    while pq:
        min_idx=0
        for i in range(1,len(pq)):
            if pq[i][0] < pq[min_idx][0]:
                min_idx=i
        f,cost,node,path=pq.pop(min_idx)
        if node in visited:
            continue
        visited.add(node)
        if node==goal:
            return cost,path
        for neighbour,edge in graph[node]:
            if neighbour not in visited:
                new_cost=cost+edge
                new_f=new_cost+heuristic[neighbour]
                pq.append((new_f,new_cost,neighbour,path+[neighbour]))
    return None,None



graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 5), ('C', 2)],
    'C': [('D', 1)],
    'D': []
}

heuristic = {
    'A': 3,
    'B': 2,
    'C': 1,
    'D': 0
}

cost, path = astar(graph, heuristic, 'A', 'D')

print("Minimum cost:", cost)
print("Path:", path)