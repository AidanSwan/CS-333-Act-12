from player import Player
from board import Board


class Game:
    def __init__(self, player_x: Player, player_o: Player):
        self.player_x = player_x
        self.player_o = player_o
        self.current_player = self.player_x
        self.status = None
        self.board = Board()

    def make_move(self, row: int, col: int) -> None:
        if self.status is not None:
            raise ValueError("Game is already over.")

        if not (0 <= row < 3 and 0 <= col < 3):
            raise ValueError("Row and column must be between 0 and 2.")

        if self.board.grid[row][col] is not None:
            raise ValueError("Cell is already occupied.")

        self.board.place_mark(row, col, self.current_player.symbol)

        winner = self.board.check_winner()
        if winner is not None:
            self.status = f"{winner} wins"
            return

        if self.board.is_full():
            self.status = "Draw"
            return

        self.current_player = self.player_o if self.current_player == self.player_x else self.player_x

    def replay(self) -> None:
        self.board = Board()
        self.current_player = self.player_x
        self.status = None