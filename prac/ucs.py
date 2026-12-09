from collections import deque

def ucs(graph,start,goal):
    pq=[(0,start,[start])]
    visited=set()
    while pq:
        min_index=0
        for i in range(1,len(pq)):
            if pq[i][0] <pq[min_index][0]:
                min_index=i
        cost,node,path=pq.pop(min_index)
        if node in visited:
            continue
        visited.add(node)
        if node==goal:
            return cost,path
        for neighbour,edge in graph[node]:
            if neighbour not in visited:
                pq.append((cost+edge,neighbour,path+[neighbour]))
    return None,None

def iterative_deepening(graph,start,goal,max_depth):
    for i in range(max_depth+1):
        path=depth_limited(graph,start,goal,i)
        if path is not None:
            return path
    return None
def depth_limited(graph,node,goal,depth,path=None):
    if path is None:
        path=[node]

    if node==goal:
        return path
    
    if depth ==0:
        return None
    for neighbour,edge_cost in graph[node]:
        if neighbour not in path:
            result=depth_limited(graph,neighbour,goal,depth-1,path+[neighbour])
            if result is not None:
                return result
    return None


# graph={}
# n=int(input("Enter the no of vertices:"))
# for i in range(n):
#     v=input("Enter the vertex:")
#     graph[v]=[]
# e=int(input("Enter the no of edges:"))
# for i in range(e):
#     u,v,cost=input("Enter edge and cost:").split()
#     cost=int(cost)
#     graph[u].append((v,cost))
#     graph[v].append((u,cost))

# start=input("Enter starting vertex:")
# goal=input("Enter the goal vertex:")

graph={
    'A':[('B',1),('C',4)],
    'B':[('D',5),('C',2)],
    'C':[('D',1)],
    'D':[]
}
cost, path = ucs(graph, 'A', 'D')
print("Minimum cost:", cost)
print("Path:", path)
path2=iterative_deepening(graph,'A','D',max_depth=2)
print("Iterative deepening dfs:",iterative_deepening(graph,'A','D',max_depth=2),"Max-depth:2")
print("Iterative deepening dfs:",iterative_deepening(graph,'A','D',max_depth=1),"Max-depth:1")
