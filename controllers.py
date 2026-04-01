import random
from boards import PegBoard

class GameController:
    def __init__(self, board):
        self.board = board

    def is_game_over(self):
        return not self.board.has_any_valid_moves()

    def get_game_result(self):
        pegs_left = self.board.count_pegs()
        if pegs_left == 1:
            return "win", pegs_left
        return "lose", pegs_left

# Concerns itself with manual moves made by a user, as well as randomizing the board.
class ManualGame(GameController):
    def try_move(self, start_pos, end_pos):
        start_r, start_c = start_pos
        end_r, end_c = end_pos

        if self.board.is_valid_move(start_r, start_c, end_r, end_c):
            self.board.make_move(start_r, start_c, end_r, end_c)
            return True
        return False
    
    # Randomizes the board
    def randomize_state(self, max_attempts=200):
        
        target_pegs = self.board.count_pegs()

        # Find how many pegs a fresh board starts with
        self.board.reset()
        initial_pegs = self.board.count_pegs()

        # Number of moves needed from the fresh board to reach target_pegs
        moves_needed = initial_pegs - target_pegs

        # If target is impossible, restore and fail
        if moves_needed < 0:
            self.board.reset()
            return False

        for _ in range(max_attempts):
            self.board.reset()
            success = True

            for _ in range(moves_needed):
                valid_moves = self.board.get_all_valid_moves()

                if not valid_moves:
                    success = False
                    break

                start_r, start_c, end_r, end_c = random.choice(valid_moves)
                self.board.make_move(start_r, start_c, end_r, end_c)

            # Must match peg count and still be playable
            if success and self.board.count_pegs() == target_pegs and self.board.has_any_valid_moves():
                return True

        return False

# Concerned with the automatic move feature, which makes random moves until a win or loss happens.
class AutoGame(GameController):
    def make_random_move(self):
        valid_moves = self.board.get_all_valid_moves()
        if not valid_moves:
            return False

        start_r, start_c, end_r, end_c = random.choice(valid_moves)
        self.board.make_move(start_r, start_c, end_r, end_c)
        return True
