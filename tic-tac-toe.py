from random import randrange

# Create board
board = [
    [1, 2, 3],
    [4, 'X', 6],
    [7, 8, 9]
]


# Display board
def display_board(board):

    for row in board:
        print("+-------+-------+-------+")

        print("|       |       |       |")

        print("|   {}   |   {}   |   {}   |".format(row[0], row[1], row[2]))

        print("|       |       |       |")

    print("+-------+-------+-------+")


# User move
def enter_move(board):

    while True:

        move = int(input("Enter your move: "))

        if move < 1 or move > 9:
            print("Invalid move. Choose between 1 and 9.")
            continue

        found = False

        for row in range(3):
            for col in range(3):

                if board[row][col] == move:
                    board[row][col] = 'O'
                    found = True

        if found:
            break
        else:
            print("Square already occupied!")


# Free squares
def make_list_of_free_fields(board):

    free = []

    for row in range(3):
        for col in range(3):

            if board[row][col] != 'X' and board[row][col] != 'O':
                free.append((row, col))

    return free


# Computer move
def draw_move(board):

    free = make_list_of_free_fields(board)

    if len(free) > 0:

        row, col = free[randrange(len(free))]

        board[row][col] = 'X'


# Check winner
def victory_for(board, sign):

    # Rows
    for row in board:
        if row.count(sign) == 3:
            return True

    # Columns
    for col in range(3):

        if board[0][col] == sign and \
           board[1][col] == sign and \
           board[2][col] == sign:
            return True

    # Diagonals
    if board[0][0] == sign and \
       board[1][1] == sign and \
       board[2][2] == sign:
        return True

    if board[0][2] == sign and \
       board[1][1] == sign and \
       board[2][0] == sign:
        return True

    return False


# Main game loop
while True:

    display_board(board)

    enter_move(board)

    if victory_for(board, 'O'):
        display_board(board)
        print("You won!")
        break

    free = make_list_of_free_fields(board)

    if len(free) == 0:
        display_board(board)
        print("Tie!")
        break

    draw_move(board)

    if victory_for(board, 'X'):
        display_board(board)
        print("Computer won!")
        break

    free = make_list_of_free_fields(board)

    if len(free) == 0:
        display_board(board)
        print("Tie!")
        break