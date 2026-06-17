# Remove marbles by jumping over them, like in checkers. The goal is to end with only one marble left, ideally in the center.
# The board is a 7x7 grid, with the corners removed. 
# "1" = marble, "0" = empty, " " = invalid space
starting_board = [
    [" ", " ", "1", "1", "1", " ", " "],
    [" ", " ", "1", "1", "1", " ", " "],
    ["1", "1", "1", "1", "1", "1", "1"],
    ["1", "1", "1", "0", "1", "1", "1"],
    ["1", "1", "1", "1", "1", "1", "1"],
    [" ", " ", "1", "1", "1", " ", " "] ,
    [" ", " ", "1", "1", "1", " ", " "]
]

def print_board(board):
    for row in board:
        print(' '.join(str(cell) for cell in row))
    print()
    

def is_valid_move(board, from_row, from_col, to_row, to_col):
    # Check array boundaries 
    if (from_row < 0 or from_row >= len(board) or from_col < 0 or from_col >= len(board[0]) or
        to_row < 0 or to_row >= len(board) or to_col < 0 or to_col >= len(board[0])):
        return False
    # No marble present
    if board[from_row][from_col] != "1":
        return False
    # Out of bounds
    if to_row < 0 or to_row >= len(board) or to_col < 0 or to_col >= len(board[0]) or board[to_row][to_col] == " ":
        return False
    # Occupied destination
    if board[to_row][to_col] != "0":
        return False
    # Must jump over a marble
    mid_row = (from_row + to_row) // 2
    mid_col = (from_col + to_col) // 2
    if board[mid_row][mid_col] != "1":
        return False
    # Must be a diagonal or straight jump of exactly 2 spaces
    if not ((from_row == to_row and abs(from_col - to_col) == 2) or (from_col == to_col and abs(from_row - to_row) == 2)):
        return False
    return True

def make_move(board, from_row, from_col, to_row, to_col):
    board[from_row][from_col] = "0"
    board[to_row][to_col] = "1"
    mid_row = (from_row + to_row) // 2
    mid_col = (from_col + to_col) // 2
    board[mid_row][mid_col] = "0"

def count_marbles(board):
    count = 0
    for row in board: 
        for cell in row:
            if cell == "1":
                count += 1
    return count

# Since we can get stuck with more than 1 marble left
def has_legal_moves(board):
    for row in range(len(board)):
        for col in range(len(board[0])):
            if board[row][col] == "1":
                # Check all 4 directions
                if is_valid_move(board, row, col, row, col + 2) or is_valid_move(board, row, col, row, col - 2) or is_valid_move(board, row, col, row + 2, col) or is_valid_move(board, row, col, row - 2, col):
                    return True
    return False
    


# Interactive mode: prompt user for moves
def interactive_mode():
    board = [row[:] for row in starting_board]  # Create a copy to avoid modifying the global board
    print("Starting board:")
    print_board(board)
    while count_marbles(board) > 1 and has_legal_moves(board):
        print("Enter your move in the format 'from_row from_col to_row to_col'. It is 0-indexed (0 is the first row/column). For example, '2 1 2 3' means move the marble at (2,1) to (2,3): ")
        move = input().strip().split()
        print()
        if len(move) != 4:
            print("Invalid input. Please enter four numbers.")
            continue
        try:
            from_row, from_col, to_row, to_col = map(int, move)
        except ValueError:
            print("Invalid input. Please enter four numbers.")
            continue    
        if is_valid_move(board, from_row, from_col, to_row, to_col):
            make_move(board, from_row, from_col, to_row, to_col)
            print_board(board)
        else:
            print("Invalid move. Please try again.")
            print()
            print_board(board)
            continue
    if (count_marbles(board) == 1):
        print("Congratulations! You won!")
    else: 
        print("No more legal moves. Game over.")

# Solver mode: attempt to find a solution
def solver_mode():
    print("Solver mode is not implemented yet. Please try the interactive mode.")
        


def main():
    print("Hello. Welcome to the Solo Noble game. The goal is to remove marbles by jumping over them, like in checkers. The goal is to end with only one marble left, ideally in the center.")
    print("There are two modes: interactive and solver. In interactive mode, you will be prompted to make moves. In solver mode, the program will attempt to find a solution for you.")
    print("Which one do you choose? (i/s): ")
    choice = input().lower()
    if choice == 'i':
        interactive_mode()
    elif choice == 's':
        solver_mode()
    print("Starting board:")
    print_board(starting_board)

if __name__ == "__main__":
    main()

