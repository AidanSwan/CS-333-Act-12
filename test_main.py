import unittest
from io import StringIO
from unittest.mock import patch
from game import Game
from board import Board
from player import Player
from main import display_board, main

class GamePlayer(unittest.TestCase):

    def test_player_name_and_symbol(self):
        player = Player("","")
        self.assertEqual(player.name, "Aidan")
        self.assertEqual(player.symbol, "X")

    def test_for_invalid_symbol(self):
        with self.assertRaises(ValueError):
            Player("Aidan", "Z")

    def test_for_invalid_empty_symbol(self):
        with self.assertRaises(ValueError):
            Player("Aidan", "")
    
    def test_for_invalid_empty_name(self):
        with self.assertRaises(ValueError):
            Player("", "X")

class GameBoard(unittest.TestCase):

    def test_board_initialization(self):
        board = Board()
        self.assertIsInstance(board, Board)

    def test_place_mark(self):
        board = Board()
        board.place_mark(0, 0, "X")
        self.assertEqual(board.check_winner(), None)

    def test_is_full(self):
        board = Board()
        self.assertFalse(board.is_full())

    def test_horizontal_win(self):
        board = Board()
        board.place_mark(0, 0, "X")
        board.place_mark(0, 1, "X")
        board.place_mark(0, 2, "X")
        self.assertEqual(board.check_winner(), "X")

    def test_vertical_win(self):
        board = Board()
        board.place_mark(0, 0, "O")
        board.place_mark(1, 0, "O")
        board.place_mark(2, 0, "O")
        self.assertEqual(board.check_winner(), "O")

    def test_diagonal_win(self):
        board = Board()
        board.place_mark(0, 0, "X")
        board.place_mark(1, 1, "X")
        board.place_mark(2, 2, "X")
        self.assertEqual(board.check_winner(), "X")

    def test_no_winner(self):
        board = Board()
        board.place_mark(0, 0, "X")
        board.place_mark(0, 1, "O")
        board.place_mark(0, 2, "X")
        self.assertEqual(board.check_winner(), None)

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

if __name__ == "__main__":
    unittest.main()