import random

# Create board with 9 empty spaces
board = [" " for _ in range(9)]

# Print board
def print_board():
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()

# Check if a player has won
def check_winner(player):
    winning_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]              # Diagonals
    ]

    for combo in winning_combinations:
        if all(board[i] == player for i in combo):
            return True

    return False

# Check for tie
def board_full():
    return " " not in board

# Get all empty spaces
def get_available_moves():
    return [i for i in range(9) if board[i] == " "]

# Smarter AI
def get_computer_move():

    # 1. Try to win
    for move in get_available_moves():
        board[move] = "O"

        if check_winner("O"):
            board[move] = " "
            return move

        board[move] = " "

    # 2. Block player from winning
    for move in get_available_moves():
        board[move] = "X"

        if check_winner("X"):
            board[move] = " "
            return move

        board[move] = " "

    # 3. Take center
    if board[4] == " ":
        return 4

    # 4. Take a corner
    corners = [0, 2, 6, 8]
    available_corners = [c for c in corners if board[c] == " "]

    if available_corners:
        return random.choice(available_corners)

    # 5. Take any remaining move
    return random.choice(get_available_moves())

# Player starts first
current_player = "X"

print("Tic-Tac-Toe vs Computer")
print("You are X")
print("Computer is O")
print()
print("Positions:")
print("1 | 2 | 3")
print("4 | 5 | 6")
print("7 | 8 | 9")

while True:

    print_board()

    # Human turn
    if current_player == "X":

        while True:
            try:
                move = int(input("Choose a position (1-9): ")) - 1

                if move < 0 or move > 8:
                    print("Please enter a number between 1 and 9.")
                    continue

                if board[move] != " ":
                    print("That spot is already taken.")
                    continue

                break

            except ValueError:
                print("Please enter a valid number.")

    # Computer turn
    else:
        print("Computer is thinking...")
        move = get_computer_move()

    # Place move
    board[move] = current_player

    # Check for winner
    if check_winner(current_player):
        print_board()

        if current_player == "X":
            print("You win!")
        else:
            print("Computer wins!")

        break

    # Check for tie
    if board_full():
        print_board()
        print("It's a tie!")
        break

    # Switch turns
    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"