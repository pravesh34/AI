import random


def random_board(n):
    return [random.randrange(n) for _ in range(n)]


def fitness(board):
    n = len(board)
    attacks = 0
    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(j - i):
                attacks += 1
    return n * (n - 1) // 2 - attacks


def select_parent(population):
    # Tournament selection: best of three randomly selected boards.
    return max(random.sample(population, 3), key=fitness)


def crossover(parent1, parent2):
    # One-point crossover.
    point = random.randint(1, len(parent1) - 1)
    return parent1[:point] + parent2[point:]


def mutate(board, rate=0.25):
    if random.random() < rate:
        board[random.randrange(len(board))] = random.randrange(len(board))
    return board


def genetic(n=8, size=60, max_generations=1000):
    population = [random_board(n) for _ in range(size)]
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
            parent1 = select_parent(population)
            parent2 = select_parent(population)
            child = crossover(parent1, parent2)
            child = mutate(child)
            new_population.append(child)

        population = new_population

    return None, max_generations, history


def show_board(board):
    for row in range(len(board)):
        print(' '.join('Q' if board[c] == row else '.' for c in range(len(board))))


def show_results(solution, generations, history):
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
        show_board(solution)


if __name__ == "__main__":
    # random.seed(7)
    solution, generations, history = genetic()
    show_results(solution, generations, history)