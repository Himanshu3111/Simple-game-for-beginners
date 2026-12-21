board = [" ", " ", " ", " ", " ", " ", " ", " ", " "]

def show_board():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()

def check_winner(player):
    wins = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6],
    ]
    for line in wins:
        if board[line[0]] == player and board[line[1]] == player and board[line[2]] == player:
            return True
    return False

print("Welcome to Tic Tac Toe!")
print("Choose a place from 1 to 9.")
print("1 2 3")
print("4 5 6")
print("7 8 9")

player = "X"
moves = 0

while True:
    show_board()
    place = int(input("Player " + player + ", choose 1 to 9: "))

    if place < 1 or place > 9:
        print("Wrong number. Try again.")
        continue

    if board[place - 1] != " ":
        print("That place is not empty. Try again.")
        continue

    board[place - 1] = player
    moves = moves + 1

    if check_winner(player):
        show_board()
        print("Player", player, "wins!")
        break

    if moves == 9:
        show_board()
        print("It is a tie!")
        break

    if player == "X":
        player = "O"
    else:
        player = "X"
