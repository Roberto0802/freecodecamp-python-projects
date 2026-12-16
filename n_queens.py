def solve_n_queens(n):
    if n < 1:
        return []

    solutions = []
    # Track occupied columns and diagonals for O(1) conflict checks
    cols = set()
    diag1 = set()  # row - col
    diag2 = set()  # row + col
    board = []

    def backtrack(row):
        if row == n:
            solutions.append(board.copy())
            return

        for col in range(n):
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue

            # Place queen
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)
            board.append(col)

            backtrack(row + 1)

            # Backtrack (undo placement)
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)
            board.pop()

    backtrack(0)
    return solutions
