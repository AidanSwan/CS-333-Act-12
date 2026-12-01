from board import Board
from game import Game
from player import Player

def display_board(board: Board) -> None:
    for row in board.grid:
        print(" | ".join(" " if cell is None else cell for cell in row))
        if row != board.grid[-1]:
            print("-" * 11)


def main() -> None:
    player_x = Player("Aidan", "X")
    player_o = Player("Bob", "O")
    game = Game(player_x, player_o)

    while game.status is None:
        display_board(game.board)
        print(f"{game.current_player.name}'s turn ({game.current_player.symbol})")
        row = int(input("Enter row (0-2): "))
        col = int(input("Enter column (0-2): "))
        try:
            game.make_move(row, col)
        except ValueError as exc:
            print(exc)

    display_board(game.board)
    print(game.status)


if __name__ == "__main__":
    main()