WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
    (0, 4, 8), (2, 4, 6),             # diagonals
]

SCORES = {'O': 1, 'X': -1, 'Draw': 0}


def display(board):
    for i in range(0, 9, 3):
        print(' | '.join(board[i:i + 3]))
    print()


def check_winner(board):
    for a, b, c in WIN_LINES:
        if board[a] == board[b] == board[c] != ' ':
            return board[a]
    if ' ' not in board:
        return 'Draw'
    return None


def minimax(board, is_ai_turn, alpha, beta):
    winner = check_winner(board)
    if winner is not None:
        return SCORES[winner]

    if is_ai_turn:
        best = -999
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                best = max(best, minimax(board, False, alpha, beta))
                board[i] = ' '
                alpha = max(alpha, best)
                if beta <= alpha:
                    break
        return best
    else:
        best = 999
        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                best = min(best, minimax(board, True, alpha, beta))
                board[i] = ' '
                beta = min(beta, best)
                if beta <= alpha:
                    break
        return best


def get_ai_move(board):
    best_score = -999
    move = None

    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            score = minimax(board, False, -999, 999)
            board[i] = ' '
            if score > best_score:
                best_score = score
                move = i

    return move


def get_human_move(board):
    while True:
        try:
            move = int(input("Your move (1-9): ")) - 1
            if 0 <= move < 9 and board[move] == ' ':
                return move
            print("Pick an empty spot between 1 and 9.")
        except ValueError:
            print("Enter a valid number.")


def play():
    board = [' '] * 9
    print("You: X | Computer: O (Positions 1-9)")
    display(board)

    while check_winner(board) is None:
        board[get_human_move(board)] = 'X'
        display(board)
        if check_winner(board) is not None:
            break

        board[get_ai_move(board)] = 'O'
        print("Computer plays:")
        display(board)

    outcome = check_winner(board)
    if outcome == 'X':
        print("You win!")
    elif outcome == 'O':
        print("You lose!")
    else:
        print("Draw!")


if __name__ == "__main__":
    play()