import unittest
from game import Game
from board import Board
from player import Player

class GameGame(unittest.TestCase):

    def test_no_winner(self):
        board = Board()
        board.place_mark(0, 0, "X")
        board.place_mark(0, 1, "O")
        board.place_mark(0, 2, "X")
        self.assertEqual(board.check_winner(), None)

    def test_other_diagonal_win(self):
        board = Board()
        board.place_mark(0, 2, "O")
        board.place_mark(1, 1, "O")
        board.place_mark(2, 0, "O")
        self.assertEqual(board.check_winner(), "O")

    def test_place_mark_rejects_invalid_mark(self):
        board = Board()
        with self.assertRaises(ValueError):
            board.place_mark(1, 1, "A")

    def test_place_mark_rejects_occupied_cell_without_overwriting(self):
        board = Board()
        board.place_mark(1, 1, "X")
        with self.assertRaises(ValueError):
            board.place_mark(1, 1, "O")
        self.assertEqual(board.grid[1][1], "X")

    def test_board_full(self):
        board = Board()
        for row in range(3):
            for col in range(3):
                board.place_mark(row, col, "X" if (row + col) % 2 == 0 else "O")
        self.assertTrue(board.is_full())

    def test_board_not_full(self):
        board = Board()
        board.place_mark(0, 0, "X")
        self.assertFalse(board.is_full())

    def test_game_status(self):
        player_x = Player("Aidan", "X")
        player_o = Player("Bob", "O")
        game = Game(player_x, player_o)
        self.assertIsNone(game.status)

    def test_make_move(self):
        player_x = Player("Aidan", "X")
        player_o = Player("Bob", "O")
        game = Game(player_x, player_o)
        game.make_move(0, 0)
        self.assertEqual(game.board.grid[0][0], "X")
        self.assertIs(game.current_player, player_o)
        game.make_move(1, 1)
        self.assertEqual(game.board.grid[1][1], "O")
        self.assertIs(game.current_player, player_x)

    def test_make_move_invalid(self):
        player_x = Player("Aidan", "X")
        player_o = Player("Bob", "O")
        game = Game(player_x, player_o)
        with self.assertRaises(ValueError):
            game.make_move(3, 3)  # Invalid move

    def test_make_move_on_occupied_cell(self):
        player_x = Player("Aidan", "X")
        player_o = Player("Bob", "O")
        game = Game(player_x, player_o)
        game.make_move(0, 0)  # First move
        with self.assertRaises(ValueError):
            game.make_move(0, 0)

    def test_game_stops_accepting_moves_after_a_win(self):
        player_x = Player("Aidan", "X")
        player_o = Player("Bob", "O")
        game = Game(player_x, player_o)
        for move in [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)]:
            game.make_move(*move)

        self.assertEqual(game.status, "X wins")
        with self.assertRaises(ValueError):
            game.make_move(2, 2)

    def test_game_reports_a_draw_when_last_move_fills_board(self):
        player_x = Player("Aidan", "X")
        player_o = Player("Bob", "O")
        game = Game(player_x, player_o)
        moves = [
            (0, 0), (0, 1), (0, 2),
            (1, 1), (1, 0), (1, 2),
            (2, 1), (2, 0), (2, 2),
        ]
        for move in moves:
            game.make_move(*move)

        self.assertTrue(game.board.is_full())
        self.assertEqual(game.status, "Draw")

    def test_replay(self):
        player_x = Player("Aidan", "X")
        player_o = Player("Bob", "O")
        game = Game(player_x, player_o)
        game.make_move(0, 0)
        game.make_move(1, 1)
        game.make_move(0, 1)
        game.make_move(2, 2)
        game.make_move(0, 2)  # X wins
        self.assertEqual(game.status, "X wins")
        game.replay()
        self.assertIsNone(game.status)
        self.assertEqual(game.board.grid, [[None] * 3 for _ in range(3)])
        self.assertIs(game.current_player, player_x)

if __name__ == "__main__":
    unittest.main()