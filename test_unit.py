import random
import unittest

from sprint import (
    EnglishBoard,
    DiamondBoard,
    TriangleBoard,
    ManualGame,
    AutoGame,
)


 # Tests the initial board setup for all three board types with given sizes.
class TestBoardSetup(unittest.TestCase):
    def test_english_board(self):
        board = EnglishBoard(7)

        self.assertEqual(board.layout[3][3], 2)   # center empty
        self.assertEqual(board.count_pegs(), 32)  # classic 7x7 English board
        self.assertTrue(board.has_any_valid_moves())

    def test_triangle_board(self):
        board = TriangleBoard(5)

        self.assertEqual(board.layout[0][0], 2)   # top empty
        self.assertEqual(board.count_pegs(), 14)  # 1+2+3+4+5 = 15 holes, one empty
        self.assertTrue(board.has_any_valid_moves())

    def test_diamond_board(self):
        board = DiamondBoard(5)

        self.assertEqual(board.layout[2][2], 2)   # center empty
        self.assertTrue(board.count_pegs() > 0)
        self.assertTrue(board.has_any_valid_moves())


# Tests that valid moves on an English Board correctly update the board state.
# Tests that invalid moves on an English Baord does nothing to the board state.
# Tests that valid moves on a Triangle Board correctly update the board state.
# NOTE: Tests done on a Diamond Board are assumed to be correct if the English board tests are valid, given the similar nature of what constitutes a valid move.
class TestManualGameplay(unittest.TestCase):
    def test_valid_move_on_english_board(self):
        board = EnglishBoard(7)
        game = ManualGame(board)

        # Initial center is empty at (3,3), so (3,1) -> (3,3) is valid
        moved = game.try_move((3, 1), (3, 3))

        self.assertTrue(moved)
        self.assertEqual(board.layout[3][1], 2)   # start now empty
        self.assertEqual(board.layout[3][2], 2)   # jumped peg removed
        self.assertEqual(board.layout[3][3], 1)   # destination now peg
        self.assertEqual(board.count_pegs(), 31)  # one peg removed total

    def test_invalid_move_on_english_board(self):
        board = EnglishBoard(7)
        game = ManualGame(board)

        before = [row[:] for row in board.layout]

        # Not a legal peg-solitaire jump
        moved = game.try_move((2, 2), (2, 3))

        self.assertFalse(moved)
        self.assertEqual(board.layout, before)

    def test_valid_move_on_triangle_board(self):
        board = TriangleBoard(5)
        game = ManualGame(board)

        # Top is empty at (0,0), so (2,0) -> (0,0) jumps over (1,0)
        moved = game.try_move((2, 0), (0, 0))

        self.assertTrue(moved)
        self.assertEqual(board.layout[2][0], 2)
        self.assertEqual(board.layout[1][0], 2)
        self.assertEqual(board.layout[0][0], 1)
        self.assertEqual(board.count_pegs(), 13)

    def test_preserving_pegcount_randomization(self):
        random.seed(12345)

        board = EnglishBoard(7)
        game = ManualGame(board)

        # Make two legal moves first so the board is not in its initial state
        self.assertTrue(game.try_move((3, 1), (3, 3)))
        self.assertTrue(game.try_move((1, 2), (3, 2)))

        peg_count_before = board.count_pegs()

        success = game.randomize_state(max_attempts=200)

        self.assertTrue(success)
        self.assertEqual(board.count_pegs(), peg_count_before)
        self.assertTrue(board.has_any_valid_moves())


# Tests the automatic gameplay by verifying that a random move only removes one peg.
# Tests the automatic gameplay by checking to see if it can play until no moves exist.
# Tests that the program returns false when no more moves can be made.
class TestAutomaticGameplay(unittest.TestCase):
    def test_removing_one_peg(self):
        random.seed(1)

        board = EnglishBoard(7)
        game = AutoGame(board)

        pegs_before = board.count_pegs()
        moved = game.make_random_move()
        pegs_after = board.count_pegs()

        self.assertTrue(moved)
        self.assertEqual(pegs_after, pegs_before - 1)

    def test_no_moves_left(self):
        random.seed(2)

        board = EnglishBoard(7)
        game = AutoGame(board)

        move_count = 0
        while game.make_random_move():
            move_count += 1

        self.assertGreater(move_count, 0)
        self.assertFalse(board.has_any_valid_moves())

    def test_returning_false_when_no_moves_exist(self):
        board = EnglishBoard(7)
        game = AutoGame(board)

        # Force a no-move board with one peg
        for r in range(len(board.layout)):
            for c in range(len(board.layout[r])):
                if board.layout[r][c] != 0:
                    board.layout[r][c] = 2

        board.layout[3][3] = 1

        self.assertFalse(board.has_any_valid_moves())
        self.assertFalse(game.make_random_move())


# Tests that the game returns a win when only one peg is left.
# Tests that the game is in a losing state when there is more than one peg and no valid moves.
class TestGameResults(unittest.TestCase):
    def test_winning(self):
        board = EnglishBoard(7)
        game = ManualGame(board)

        # Force a win state
        for r in range(len(board.layout)):
            for c in range(len(board.layout[r])):
                if board.layout[r][c] != 0:
                    board.layout[r][c] = 2

        board.layout[3][3] = 1

        self.assertTrue(game.is_game_over())
        self.assertEqual(game.get_game_result(), ("win", 1))

    def test_losing(self):
        board = EnglishBoard(7)
        game = ManualGame(board)

        # Force a no-move loss state with two separated pegs
        for r in range(len(board.layout)):
            for c in range(len(board.layout[r])):
                if board.layout[r][c] != 0:
                    board.layout[r][c] = 2

        board.layout[2][2] = 1
        board.layout[4][4] = 1

        self.assertTrue(game.is_game_over())
        self.assertEqual(game.get_game_result(), ("lose", 2))


if __name__ == "__main__":
    unittest.main()