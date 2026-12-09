import random
def fitness(state):
    n=len(state)
    conflicts=0
    total=n*(n-1)//2
    for i in range(n):
        for j in range(i+1,n):
            if state[i]==state[j]:
                conflicts+=1
            elif abs(state[i]-state[j])==abs(i-j):
                conflicts+=1
    return total-conflicts

def create_population(n,size):
    population=[]
    for i in range(size):
        p=[random.randint(0,n-1)for _ in range(n)]
        population.append(p)
    return population

def selection(population):
    a=random.choice(population)
    b=random.choice(population)
    if fitness(a)>fitness(b):
        return a
    else:
        return b

def crossover(p1,p2):
    point=random.randint(1,len(p2)-1)
    child=p1[:point]+p2[point:]
    return child
def mutation(child):
    if random.random() <0.1:
        row=random.randint(0,len(child)-1)
        col=random.randint(0,len(child)-1)
        child[col]=row
    return child

def genetic_mutation(n,population_Size,max_gen):
    population=create_population(n,population_Size)
    for generation in range(max_gen):
        population.sort(key=fitness,reverse=True)
        best=population[0]
        if best == n*(n-1)/2:
            return best,generation
        new_population=[best]
        while len(new_population)<population_Size:
            p1=selection(population)
            p2=selection(population)
            child=crossover(p1,p2)
            mutation(child)
            new_population.append(child)
        population=new_population
    return None,max_gen