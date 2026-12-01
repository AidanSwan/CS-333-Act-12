class Board:
    def __init__(self):
        self.grid = [[None for _ in range(3)] for _ in range(3)]

    def place_mark(self, row: int, col: int, mark: str) -> None:
        if not (0 <= row < 3 and 0 <= col < 3):
            raise ValueError("Row and column must be between 0 and 2.")
        if self.grid[row][col] is not None:
            raise ValueError("Cell is already occupied.")
        if mark not in {"X", "O"}:
            raise ValueError("Mark must be 'X' or 'O'.")
        self.grid[row][col] = mark

    def is_full(self) -> bool:
        return all(cell is not None for row in self.grid for cell in row)

    def check_winner(self) -> str | None:
        for row in self.grid:
            if row[0] is not None and row[0] == row[1] == row[2]:
                return row[0]

        for col in range(3):
            if self.grid[0][col] is not None and self.grid[0][col] == self.grid[1][col] == self.grid[2][col]:
                return self.grid[0][col]

        if self.grid[0][0] is not None and self.grid[0][0] == self.grid[1][1] == self.grid[2][2]:
            return self.grid[0][0]

        if self.grid[0][2] is not None and self.grid[0][2] == self.grid[1][1] == self.grid[2][0]:
            return self.grid[0][2]

        return None
