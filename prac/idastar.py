def ida_star(graph,heuristic,start,goal):
    def dfs(node,cost,path,threshold):
        f=cost+heuristic[node]
        if f>threshold:
            return None,f
        if node==goal:
            return (path,cost),f
        min_threshold=float('inf')
        for neighbour,edge in graph[node]:
            if neighbour not in path:
                new_cost=cost+edge
                result,new_threshold=dfs(neighbour,new_cost,path+[neighbour],threshold)
                if result is not None:
                    return result,new_threshold
                min_threshold=min(min_threshold,new_threshold)
        return None,min_threshold

    threshold=[start]
    while True:
        result,new_threshold=dfs(start,0,[start],threshold)
        if result is not None:
            return result
        if threshold == float('inf'):
            return None,None
        threshold=new_threshold

