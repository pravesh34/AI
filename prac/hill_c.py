import random
def heuristic(state):
    n=len(state)
    conflicts=0
    for i in range(n):
        for j in range(i+1,n):
            if state[i] == state[j]:
                conflicts+=1
            elif abs(state[i]-state[j])==abs(i-j):
                conflicts+=1
    return conflicts

def get_neighbours(state):
    neighbors=[]
    for col in range(len(state)):
        for row in range(len(state)):
            new_state=state[:]
            new_state[col]=row
            if new_state !=state:
                neighbors.append(new_state)
    return neighbors

def hill_climb(n):
    state=[random.randint(0,n-1) for _ in range(n)]
    while True:
        current_h=heuristic(state)
        if current_h == 0:
            return state,current_h
        neighbors=get_neighbours(state)
        best_h=current_h
        best_state=state
        for neighbor in neighbors:
            neighbor_h=heuristic(neighbor)
            if neighbor_h <best_h:
                best_h=neighbor_h
                best_state=neighbor

        if best_state== state:
            return None,None
        state=best_state
def stochastic_hillclimb(n):
    state=[random.randint(0,n-1)for _ in range(n)]
    while True:
        curr_h=heuristic(state)
        if curr_h==0:
            return state,heuristic(state)
        neighbours=get_neighbours(state)
        best_state=state
        best_h=curr_h
        better=[]
        for neighbour in neighbours:
            n_h=heuristic(neighbour)
            if n_h < best_h:
                better.append(neighbour)
            if not better:
                return None
        state=random.choice(better)

def random_walk(n):
    state=[random.randint(0,n-1)for _ in range(n)]
    for i in range(1000):
        if heuristic(state)==0:
            return state
        neighbors=get_neighbours(state)
        state=random.choice(neighbors)
    return None

def random_restart(n):
    while True:
        state=[random.randint(0,n-1)for _ in range(n)]
        while True:
            if heuristic(state) == 0:
                return state
            neighbors=get_neighbours(state)
            best=min(neighbors,key=heuristic)
            if heuristic(best) > heuristic(state):
                break
            state=best
            
n=8
sol,h=hill_climb(n)
print(sol,h)
            