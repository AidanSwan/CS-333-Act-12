import unittest
from game import Game
from board import Board
from player import Player

class BoardTestCase(unittest.TestCase):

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

if __name__ == "__main__":
    unittest.main()