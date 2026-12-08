"""Q8: Solve the queens puzzle by evolving a group of boards.
Each list gives one queen's row for every column.
Fewer attacking pairs means better fitness. Select parents, mix them,
sometimes change one queen, and repeat until a solution or time limit.
"""
import random


def fitness(board):
    n = len(board)
    attacks = 0
    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j] or abs(board[i] - board[j]) == j - i:
                attacks += 1
    return n * (n - 1) // 2 - attacks


def genetic(n=8, size=60, max_generations=1000):
    population = [[random.randrange(n) for _ in range(n)] for _ in range(size)]
    target = n * (n - 1) // 2
    history = []
    for generation in range(max_generations + 1):
        population.sort(key=fitness, reverse=True)
        best = population[0].copy()
        history.append(best)
        if generation == 0:
            print("Initial best state:", best)
        if fitness(best) == target:
            return best, generation, history
        if generation == max_generations:
            break
        new_population = population[:2]  # Elitism preserves the two best.
        while len(new_population) < size:
            # Tournament selection: best of three randomly selected boards.
            parent1 = max(random.sample(population, 3), key=fitness)
            parent2 = max(random.sample(population, 3), key=fitness)
            point = random.randint(1, n - 1)
            child = parent1[:point] + parent2[point:]  # One-point crossover.
            if random.random() < 0.25:
                child[random.randrange(n)] = random.randrange(n)  # Mutation.
            new_population.append(child)
        population = new_population
    return None, max_generations, history


if __name__ == "__main__":
    random.seed(7)
    solution, generations, history = genetic()
    print("Iterations (generations):", generations)
    # GA has a generation history, not a sequence of legal puzzle moves.
    print("Best-state history (changes only):")
    previous = None
    for generation, state in enumerate(history):
        if state != previous:
            print(generation, state, "Fitness:", fitness(state))
            previous = state
    if solution is None:
        print("Failure: no solution within generation limit.")
    else:
        print("Goal state:", solution)
        for row in range(len(solution)):
            print(' '.join('Q' if solution[c] == row else '.'
                           for c in range(len(solution))))
