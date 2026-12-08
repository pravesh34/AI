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

    for col in range(len(board)):
        for row in range(len(board)):
            if row != board[col]:
                new = board.copy()
                new[col] = row
                result.append(new)

    return result


def hill_climb(board, stochastic=False, max_steps=100):
    board = board.copy()
    path = [board.copy()]

    for _ in range(max_steps):
        if conflicts(board) == 0:
            break

        neigh = neighbors(board)
        neigh.sort(key=conflicts)

        better = [b for b in neigh if conflicts(b) < conflicts(board)]

        if not better:
            break

        board = random.choice(better) if stochastic else better[0]
        path.append(board.copy())

    return board, path


def random_walk(board, max_steps=10000):
    board = board.copy()
    path = [board.copy()]

    for _ in range(max_steps):
        if conflicts(board) == 0:
            return board, path

        neigh = neighbors(board)

        # Choose a random better neighbor if available
        better = [b for b in neigh if conflicts(b) < conflicts(board)]

        if better:
            board = random.choice(better)
        else:
            board = random.choice(neigh)

        path.append(board.copy())

    return board, path


def random_restart(n, attempts=100):
    best = None
    best_path = []

    for _ in range(attempts):
        start = [random.randrange(n) for _ in range(n)]
        board, path = hill_climb(start)

        if best is None or conflicts(board) < conflicts(best):
            best = board
            best_path = path

        if conflicts(board) == 0:
            return board, path

    return best, best_path


def show_board(board):
    n = len(board)

    print("  " + " ".join(str(i) for i in range(n)))
    print("  " + "--" * n)

    for row in range(n):
        print(row, end=" | ")

        for col in range(n):
            if board[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")

        print()


def show_path(name, board, path):
    print("\n" + "=" * 35)
    print(name)
    print("=" * 35)

    print("\nPath:")

    for i, state in enumerate(path):
        print(i, state, "Conflicts:", conflicts(state))

    print("\nFinal Board:")
    show_board(board)

    print("\nConflicts:", conflicts(board))
    print("Success!" if conflicts(board) == 0 else "No solution found")


if __name__ == "__main__":
    random.seed(7)

    n = 8
    initial = [random.randrange(n) for _ in range(n)]

    print("Initial Board:")
    show_board(initial)

    board, path = hill_climb(initial)
    show_path("Hill Climbing", board, path)

    board, path = hill_climb(initial, stochastic=True)
    show_path("Stochastic Hill Climbing", board, path)

    board, path = random_walk(initial)
    show_path("Random Walk", board, path)

    board, path = random_restart(n)
    show_path("Random Restart", board, path)