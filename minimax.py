"""Q9: Play tic-tac-toe against the computer.
The human is X and the computer is O. Minimax tries future moves and
chooses the computer move with the best result. Enter positions 1 to 9.
"""


def display(board):
    for i in range(0, 9, 3):
        print(' | '.join(board[i:i + 3]))
    print()


def result(board):
    lines = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
             (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
    for a, b, c in lines:
        if board[a] == board[b] == board[c] != ' ':
            return board[a]
    return 'Draw' if ' ' not in board else None


def minimax(board, maximizing):
    outcome = result(board)
    if outcome is not None:
        return {'O': 1, 'X': -1, 'Draw': 0}[outcome]
    best = -float('inf') if maximizing else float('inf')
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O' if maximizing else 'X'
            score = minimax(board, not maximizing)
            board[i] = ' '
            best = max(best, score) if maximizing else min(best, score)
    return best


def best_move(board):
    best_score, move = -float('inf'), None
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            score = minimax(board, False)
            board[i] = ' '
            if score > best_score:
                best_score, move = score, i
    return move


def play():
    board = [' '] * 9
    print("Human: X, computer: O. Positions are 1-9, row by row.")
    display(board)
    while result(board) is None:
        try:
            move = int(input("Your position (1-9): ")) - 1
        except ValueError:
            print("Enter a number.")
            continue
        if not 0 <= move < 9 or board[move] != ' ':
            print("Choose an empty position from 1 to 9.")
            continue
        board[move] = 'X'
        display(board)
        if result(board) is not None:
            break
        board[best_move(board)] = 'O'
        print("Computer plays:")
        display(board)
    print({'X': 'You win!', 'O': 'You lose!', 'Draw': 'Draw!'}[result(board)])


if __name__ == "__main__":
    play()
