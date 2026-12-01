# Author: Eric Cunningham
# GitHub username: emc05c
# Date: 6/6/2026
# Description: Synchronized unit tests for the AnimalGame portfolio project.

import unittest
from AnimalGame import AnimalGame


class TestAnimalGame(unittest.TestCase):

    def test_piece_distances(self):
        """Tests that pieces move only their allowed distances.
        Sliding pieces may move less than their maximum range.
        Jumping pieces must move exactly their required distance."""

        # --- WOMBAT (Diagonal sliding up to 3 squares, or orthogonal 1) ---
        # 1-square diagonal move
        game = AnimalGame()
        self.assertTrue(game.make_move('c1', 'd2'))

        # 2-square diagonal move
        game = AnimalGame()
        self.assertTrue(game.make_move('b1', 'a2'))
        self.assertTrue(game.make_move('a7', 'a5'))
        self.assertTrue(game.make_move('c1', 'e3'))

        # 3-square diagonal move (ensuring turn order alternates cleanly)
        game = AnimalGame()
        self.assertTrue(game.make_move('b1', 'a2'))
        self.assertTrue(game.make_move('a7', 'a5'))
        self.assertTrue(game.make_move('c1', 'f4'))

        # Invalid 4-square diagonal move
        game = AnimalGame()
        self.assertTrue(game.make_move('b1', 'a2'))
        self.assertTrue(game.make_move('a7', 'a5'))
        self.assertFalse(game.make_move('c1', 'g5'))

        # --- QUOKKA (Orthogonal sliding up to 4 squares, or diagonal 1) ---
        # 1-square move
        game = AnimalGame()
        self.assertTrue(game.make_move('d1', 'd2'))

        # 2-square move
        game = AnimalGame()
        self.assertTrue(game.make_move('c1', 'b2'))
        self.assertTrue(game.make_move('a7', 'a5'))
        self.assertTrue(game.make_move('d1', 'd3'))

        # 3-square move
        game = AnimalGame()
        self.assertTrue(game.make_move('c1', 'b2'))
        self.assertTrue(game.make_move('a7', 'a5'))
        self.assertTrue(game.make_move('e1', 'f2'))
        self.assertTrue(game.make_move('b7', 'b6'))
        self.assertTrue(game.make_move('d1', 'd4'))

        # 4-square move
        game = AnimalGame()
        self.assertTrue(game.make_move('c1', 'b2'))
        self.assertTrue(game.make_move('a7', 'a5'))
        self.assertTrue(game.make_move('e1', 'f2'))
        self.assertTrue(game.make_move('b7', 'b6'))
        self.assertTrue(game.make_move('d1', 'd5'))

        # Invalid 5-square move
        game = AnimalGame()
        self.assertTrue(game.make_move('c1', 'b2'))
        self.assertTrue(game.make_move('a7', 'a5'))
        self.assertTrue(game.make_move('e1', 'f2'))
        self.assertTrue(game.make_move('b7', 'b6'))
        self.assertFalse(game.make_move('d1', 'd6'))

        # --- BELUGA (Jumping exactly 2 orthogonal, or diagonal 1) ---
        game = AnimalGame()
        self.assertFalse(game.make_move('a1', 'a2'))
        game = AnimalGame()
        self.assertTrue(game.make_move('a1', 'a3'))
        game = AnimalGame()
        self.assertFalse(game.make_move('a1', 'a4'))

        # --- AXOLOTL (Jumping exactly 1 diagonal, or orthogonal 1) ---
        game = AnimalGame()
        self.assertTrue(game.make_move('b1', 'c2'))
        game = AnimalGame()
        self.assertFalse(game.make_move('b1', 'd3'))

    def test_piece_directions(self):
        """Tests that pieces move only in valid directions,
        including their allowed 1-square alternative direction."""

        # Beluga
        game = AnimalGame()
        self.assertTrue(game.make_move('a1', 'a3'))
        game = AnimalGame()
        self.assertTrue(game.make_move('a1', 'b2'))
        game = AnimalGame()
        self.assertFalse(game.make_move('a1', 'c3'))

        # Quokka
        game = AnimalGame()
        self.assertTrue(game.make_move('d1', 'e2'))
        game = AnimalGame()
        self.assertFalse(game.make_move('d1', 'f3'))

        # Axolotl
        game = AnimalGame()
        self.assertTrue(game.make_move('b1', 'b2'))
        game = AnimalGame()
        self.assertFalse(game.make_move('b1', 'b3'))

        # Wombat
        game = AnimalGame()
        self.assertTrue(game.make_move('c1', 'c2'))
        game = AnimalGame()
        self.assertFalse(game.make_move('c1', 'c3'))

    def test_sliding_vs_jumping(self):
        """Tests that sliding pieces are blocked by intervening pieces
        while jumping pieces are not blocked."""

        # Quokka blocked by piece on path
        game = AnimalGame()
        self.assertTrue(game.make_move('b1', 'c2'))
        self.assertTrue(game.make_move('b7', 'c6'))
        self.assertTrue(game.make_move('c2', 'd3'))
        self.assertTrue(game.make_move('c6', 'd5'))
        self.assertFalse(game.make_move('d1', 'd4'))
        self.assertTrue(game.make_move('d1', 'd2'))

        # Beluga jumps over blocker
        game2 = AnimalGame()
        self.assertTrue(game2.make_move('b1', 'b2'))
        self.assertTrue(game2.make_move('a7', 'a5'))
        self.assertTrue(game2.make_move('b2', 'a2'))
        self.assertTrue(game2.make_move('b7', 'c6'))
        self.assertTrue(game2.make_move('a1', 'a3'))

        # Quokka blocked horizontally
        game3 = AnimalGame()
        self.assertFalse(game3.make_move('d1', 'a1'))

    def test_captures(self):
        """Tests captures and prevents friendly-fire captures."""

        # Friendly fire illegal
        game = AnimalGame()
        self.assertFalse(game.make_move('b1', 'a1'))
        self.assertFalse(game.make_move('d1', 'c1'))

        # Enemy capture
        game2 = AnimalGame()
        self.assertTrue(game2.make_move('a1', 'a3'))
        self.assertTrue(game2.make_move('a7', 'a5'))
        self.assertTrue(game2.make_move('a3', 'a5'))

        # Capturing piece occupies square
        self.assertTrue(game2.make_move('b7', 'c6'))
        self.assertTrue(game2.make_move('a5', 'a7'))

    def test_turn_order(self):
        """Tests that players alternate turns correctly."""
        game = AnimalGame()
        self.assertFalse(game.make_move('a7', 'a5'))
        self.assertTrue(game.make_move('a1', 'a3'))
        self.assertFalse(game.make_move('b1', 'c2'))
        self.assertTrue(game.make_move('a7', 'a5'))
        self.assertFalse(game.make_move('b7', 'c6'))
        self.assertTrue(game.make_move('b1', 'c2'))

    def test_game_state(self):
        """Tests that get_game_state correctly reports game outcomes
        when a Quokka is captured."""

        # Initial state
        game = AnimalGame()
        self.assertEqual(game.get_game_state(), 'UNFINISHED')

        # State remains unfinished after normal moves
        self.assertTrue(game.make_move('a1', 'a3'))
        self.assertEqual(game.get_game_state(), 'UNFINISHED')
        self.assertTrue(game.make_move('b7', 'c6'))
        self.assertEqual(game.get_game_state(), 'UNFINISHED')

        # Tangerine wins by capturing Quokka
        game2 = AnimalGame()
        self.assertTrue(game2.make_move('c1', 'b2'))
        self.assertTrue(game2.make_move('a7', 'a5'))
        self.assertTrue(game2.make_move('e1', 'f2'))
        self.assertTrue(game2.make_move('g7', 'g5'))
        self.assertTrue(game2.make_move('d1', 'd5'))
        self.assertTrue(game2.make_move('c7', 'b6'))
        self.assertTrue(game2.make_move('d5', 'd7'))  # Quokka captured!
        self.assertEqual(game2.get_game_state(), 'TANGERINE_WON')
        self.assertFalse(game2.make_move('b6', 'a5'))

        # Amethyst wins by capturing Quokka
        game3 = AnimalGame()
        self.assertTrue(game3.make_move('b1', 'a2'))
        self.assertTrue(game3.make_move('c7', 'b6'))
        self.assertTrue(game3.make_move('c1', 'b2'))
        self.assertTrue(game3.make_move('e7', 'f6'))
        self.assertTrue(game3.make_move('g1', 'g3'))
        self.assertTrue(game3.make_move('d7', 'd3'))
        self.assertTrue(game3.make_move('g3', 'g5'))
        self.assertTrue(game3.make_move('d3', 'd1'))  # Quokka captured!
        self.assertEqual(game3.get_game_state(), 'AMETHYST_WON')


if __name__ == '__main__':
    unittest.main()
