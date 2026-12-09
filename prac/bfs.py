graph={}

def bfs(start,graph):
    queue=[start]
    visited=[]
    while queue:
        node=queue.pop(0)
        if node not in visited:
            visited.append(node)
        for neighbors in graph[node]:
            if neighbors not in visited:
                queue.append(neighbors)
    return visited

def dfs(start,graph):
    visited=[]
    stack=[start]
    while stack:
        node=stack.pop()
        if node not in visited:
            visited.append(node)
        for neighbors in stack[node]:
            if neighbors not in visited:
                stack.append(neighbors)
    return visited
n=int(input("Enter no of vertices:"))
for i in range(n):
    v=input("Enter vertex:")
    graph[v]=[]

e=int(input("Enter no of edges:"))
for i in range(e):
    u,v=input("Enter edge:").split()
    graph[u].append(v)
    graph[v].append(u)

start=input("Enter the starting vertex:")

print(bfs(start,graph))