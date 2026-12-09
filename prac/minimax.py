def display(board):
    for i in range(0,9,3):
        print(board[i],"|",board[i+1],"|",board[i+2])
        print("------------------")

def check_winner(board):
    wins=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a,b,c in wins:
        if board[a]==board[b]==board[c]!='':
            return board[a]
    return None

def minimax(board,is_max,alpha,beta):
    if check_winner(board)=='X':
        return -1
    if check_winner(board)=='O':
        return 1
    if '' not in board:
        return 0

    if is_max:
        best_score=-float('inf')
        for i in range(9):
            if board[i]=='':
                board[i]='O'
                score=minimax(board,False,alpha,beta)
                board[i]=''
                best_score=max(score,best_score)
                alpha=max(alpha,best_score)
                if beta<=alpha:
                    break
        return best_score
    else:
        best_score=float('inf')
        for i in range(9):
            if board[i]=='':
                board[i]='X'
                score=minimax(board,True,alpha,beta)
                board[i]=''
                best_score=min(best_score,score)
                beta=min(best_score,beta)
                if beta<=alpha:
                    break
        return best_score
def computer_move(board):
    alpha=-float('inf')
    beta=float('inf')
    best_move=-1
    best_score=-float('inf')
    for i in range(9):
        if board[i]=='':
            board[i]='O'
            score=minimax(board,False,alpha,beta)
            board[i]=''
            if score> best_score:
                best_score=score
                best_move=i
    return best_move

def play_game():
    board=['']*9
    while True:
        display(board)
        move=int(input("enter your move(0 to 8):"))
        board[move]='X'
        if check_winner(board)=='X':
            display(board)
            print("You Win!")
            break
        if '' not in board:
            print("Game draw")
        move=computer_move(board)
        board[move]='O'
        if check_winner(board) == 'O':
            display(board)
            print("You Lose! Computer Wins!")
            break
        if '' not in board:
            display(board)
            print("Draw!")
            break
play_game()
