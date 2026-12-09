graph = {
    'A': [('B', 2), ('C', 4)],
    'B': [('D', 3), ('E', 5)],
    'C': [('F', 2)],
    'D': [],
    'E': [],
    'F': []
}

heuristic = {
    'A': 5,
    'B': 3,
    'C': 2,
    'D': 4,
    'E': 2,
    'F': 0
}
def rbfs(graph,heuristic,node,goal,g,f_limit,path):
    if node==goal:
        return path,g
    successors=[]
    for neighbour,edge in graph[node]:
        new_g=g+cost
        f=max(heuristic[neighbour]+new_g,heuristic[node]+g)
        successors.append([f,neighbour,new_g])

    if not successors:
        return None, float('inf')
    while True:
        successors.sort(key=lambda x:x[0])
        best=successors[0]
        if best[0] > f_limit:
            return None,best[0]
        alternative=successors[1][0] if len(successors) >1 else float('inf')
        result,new_f=rbfs(graph,heuristic,best[1],goal,best[2],min(f_limit,alternative),path+[best[1]])
        if result is not None:
            return result,new_f
        best[0]=new_f

path,cost=rbfs(graph,heuristic,'A','F',0,float('inf'),['A'])