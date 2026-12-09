initial = [
    [1, 2, 3],
    [4, 0, 6],
    [7, 5, 8]
]

goal = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]
]
def heuristic(state):
    distance=0
    for i in range(3):
        for j in range(3):
            value=state[i][j]
            if value != 0:
                goal_x =(value-1)//3
                goal_y=(value-1)%3
                distance+=abs(i-goal_x) +abs(j-goal_y)
    return distance

def getneighbour(state):
    neighbour=[]
    for i in range(3):
        for j in range(3):
            if state[i][j]==0:
                x,y=i,j
    moves=[(0,1),(0,-1),(1,0),(-1,0)]
    for dx,dy in moves:
        nx=dx+x
        ny=dy+y
        if 0<=nx <3 and 0<=ny<3:
            new_state=[row[:] for row in state]
            new_state[x][y],new_state[nx][ny]=new_state[nx][ny],new_state[x][y]
            neighbour.append(new_state)
    return neighbour

def local_beam(initial,k):
    beam=[(initial,[initial])]
    visited={tuple(map(tuple,initial))}
    itr=0
    while beam:
        itr+=1
        candidates=[]
        for state,path in beam:
            if state==goal:
                return path,itr
            neighbours=getneighbour(state)
            for neighbour in neighbours:
                key=tuple(map(tuple,neighbour))
                if key not in visited:
                    visited.add(tuple(map(tuple,neighbour)))
                    new_path=path+[neighbour]
                    candidates.append((neighbour,new_path))
        if not candidates:
            break
        candidates.sort(key=lambda x:heuristic(x[0]))
        beam=candidates[:k]

    return None

def display(state):
    for row in state:
        print(row)
    print()


k = 2

print("Initial State:")
display(initial)

print("Goal State:")
display(goal)

path, iterations = local_beam(initial, k)

print("Iterations:", iterations)

if path:
    print("Solution Found!")

    for i, state in enumerate(path):
        print("Step", i)
        display(state)

else:
    print("Solution not found")