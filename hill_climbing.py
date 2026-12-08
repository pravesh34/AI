"""Q6: Put queens on a board so none attack each other.
board[column] gives the queen's row in that column.
Try moves that reduce attacking pairs; some versions use randomness.
The search may get stuck or reach its step limit.
"""
import random


def conflicts(board):
    count = 0
    for i in range(len(board)):
        for j in range(i + 1, len(board)):
            if board[i] == board[j] or abs(board[i] - board[j]) == j - i:
                count += 1
    return count


def neighbors(board):
    result = []
    for column in range(len(board)):
        for row in range(len(board)):
            if row != board[column]:
                new = board.copy()
                new[column] = row
                result.append(new)
    return result


def hill_climb(board, stochastic=False, max_steps=100):
    board = board.copy()
    steps = 0
    while steps < max_steps and conflicts(board) > 0:
        better = [b for b in neighbors(board) if conflicts(b) < conflicts(board)]
        if not better:
            break
        board = random.choice(better) if stochastic else min(better, key=conflicts)
        steps += 1
    return board, steps


def random_walk(board, max_steps=10000):
    board = board.copy()
    for step in range(max_steps + 1):
        if conflicts(board) == 0:
            return board, step
        if step < max_steps:
            # A random move may improve, worsen, or preserve the score.
            column = random.randrange(len(board))
            rows = [r for r in range(len(board)) if r != board[column]]
            board[column] = random.choice(rows)
    return board, max_steps


def random_restart(n, attempts=100):
    total_steps = 0
    best = None
    for attempt in range(attempts):
        start = [random.randrange(n) for _ in range(n)]
        board, steps = hill_climb(start)
        total_steps += steps
        if best is None or conflicts(board) < conflicts(best):
            best = board
        if conflicts(board) == 0:
            return board, total_steps
    return best, total_steps


def show(name, board, steps):
    print(name, "Board:", board, "Steps:", steps, "Conflicts:", conflicts(board))
    print("Success" if conflicts(board) == 0 else "No solution within this run")


if __name__ == "__main__":
    random.seed(7)  # Remove for different results each run.
    n = 8
    initial = [random.randrange(n) for _ in range(n)]
    print("Initial:", initial)
    show("Hill climbing", *hill_climb(initial))
    show("Stochastic hill climbing", *hill_climb(initial, stochastic=True))
    show("Random walk", *random_walk(initial))
    show("Random restart", *random_restart(n))
