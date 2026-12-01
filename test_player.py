import unittest
from game import Game
from board import Board
from player import Player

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

if __name__ == "__main__":
    unittest.main()