"""
Level 3 - Task 3
N-Queens Solver

Places N queens on an N x N chessboard so that
no two queens can attack each other.
"""


EMPTY = "."
QUEEN = "Q"


def display_grid(positions, size):
    """Create and display the completed chessboard."""
    for row_number in range(size):
        line = []

        for column_number in range(size):
            if positions[row_number] == column_number:
                line.append(QUEEN)
            else:
                line.append(EMPTY)

        print(" ".join(line))


def find_arrangement(size):
    """
    Search for one valid queen arrangement.

    Three sets keep track of occupied columns and diagonals,
    avoiding repeated scanning of previously filled rows.
    """
    chosen_columns = set()
    descending_diagonals = set()
    ascending_diagonals = set()
    positions = [-1] * size

    def place(row):
        if row == size:
            return True

        for column in range(size):
            diagonal_down = row - column
            diagonal_up = row + column

            if column in chosen_columns:
                continue

            if diagonal_down in descending_diagonals:
                continue

            if diagonal_up in ascending_diagonals:
                continue

            positions[row] = column
            chosen_columns.add(column)
            descending_diagonals.add(diagonal_down)
            ascending_diagonals.add(diagonal_up)

            if place(row + 1):
                return True

            positions[row] = -1
            chosen_columns.remove(column)
            descending_diagonals.remove(diagonal_down)
            ascending_diagonals.remove(diagonal_up)

        return False

    return positions if place(0) else None


def read_board_size():
    """Read and validate the requested board size."""
    while True:
        entered = input("Enter the number of queens: ").strip()

        try:
            value = int(entered)

            if value < 1:
                print("Please enter a positive integer.")
                continue

            return value

        except ValueError:
            print("That is not a valid integer.")


def start_program():
    """Run the N-Queens application."""
    print("\n" + "=" * 34)
    print("         N-QUEENS SOLVER")
    print("=" * 34)

    board_size = read_board_size()
    solution = find_arrangement(board_size)

    if solution is None:
        print(f"\nNo arrangement was found for {board_size} queens.")
        return

    print(f"\nValid arrangement for {board_size} queens:\n")
    display_grid(solution, board_size)


if __name__ == "__main__":
    start_program()
