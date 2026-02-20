def print_board(board):
    print("\n")
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print("\n")

def check_winner(board, player):
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    for condition in win_conditions:
        if board[condition[0]] == board[condition[1]] == board[condition[2]] == player:
            return True
    return False


def is_draw(board):
    return " " not in board

def minimax(board, is_maximizing):
    if check_winner(board, "O"):
        return 1
    if check_winner(board, "X"):
        return -1
    if is_draw(board):
        return 0

    if is_maximizing:
        best_score = -1000
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(board, False)
                board[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = 1000
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(board, True)
                board[i] = " "
                best_score = min(score, best_score)
        return best_score


def best_move(board):
    best_score = -1000
    move = -1
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    return move


def tic_tac_toe():
    board = [" "] * 9

    while True:
        print_board(board)

        # Human Move
        position = int(input("Enter your move (1-9): ")) - 1

        if board[position] != " ":
            print("Invalid move! Try again.")
            continue

        board[position] = "X"

        if check_winner(board, "X"):
            print_board(board)
            print("You Win!")
            break

        if is_draw(board):
            print_board(board)
            print("It's a Draw!")
            break

        print("Computer is thinking...")
        move = best_move(board)
        board[move] = "O"

        if check_winner(board, "O"):
            print_board(board)
            print("Computer Wins!")
            break

        if is_draw(board):
            print_board(board)
            print("It's a Draw!")
            break

tic_tac_toe()
