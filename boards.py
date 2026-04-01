class PegBoard:

    # Directions for the different board games. DIRECTIONS allows movement along an X and Y axis,
    # while TRI_DIRECTIONS allows movement diagonally.
    DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    TRI_DIRECTIONS = [(0, -1), (0, 1), (-1, -1), (-1, 0), (1, 0), (1, 1)]

    # Initializer for the class.
    def __init__(self, size):
        self.validate_size(size)
        self.size = size
        self.layout = self.generate_layout()


    # Validates the size of the board. Must be an odd integer greater than or equal to 5.
    def validate_size(self, size):
        if not isinstance(size, int):
            raise ValueError("Board size must be an integer.")
        if size < 5:
            raise ValueError("Board size must be at least 5.")
        if size % 2 == 0:
            raise ValueError("Board size must be odd.")

    def generate_layout(self):
        raise NotImplementedError("Subclasses must implement generate_layout().")

    def get_directions(self):
        raise NotImplementedError("Subclasses must implement get_directions().")

    def is_valid_position(self, r, c):
        return 0 <= r < len(self.layout) and 0 <= c < len(self.layout[r]) and self.layout[r][c] != 0

    # Checks if a move made by a user is valid.
    def is_valid_move(self, start_r, start_c, end_r, end_c):
        if not self.is_valid_position(start_r, start_c):
            return False
        if not self.is_valid_position(end_r, end_c):
            return False
        if self.layout[start_r][start_c] != 1:
            return False
        if self.layout[end_r][end_c] != 2:
            return False

        for dr, dc in self.get_directions():
            if end_r == start_r + 2 * dr and end_c == start_c + 2 * dc:
                mid_r = start_r + dr
                mid_c = start_c + dc
                if self.is_valid_position(mid_r, mid_c) and self.layout[mid_r][mid_c] == 1:
                    return True

        return False

    # Makes a move on the board.
    def make_move(self, start_r, start_c, end_r, end_c):
        mid_r = (start_r + end_r) // 2
        mid_c = (start_c + end_c) // 2

        self.layout[start_r][start_c] = 2
        self.layout[mid_r][mid_c] = 2
        self.layout[end_r][end_c] = 1

    # Retrieves all valid moves from the current board state.
    def get_all_valid_moves(self):
        moves = []
        for r in range(len(self.layout)):
            for c in range(len(self.layout[r])):
                if self.layout[r][c] != 1:
                    continue
                for dr, dc in self.get_directions():
                    end_r = r + 2 * dr
                    end_c = c + 2 * dc
                    if self.is_valid_move(r, c, end_r, end_c):
                        moves.append((r, c, end_r, end_c))
        return moves

    # Checks if there are any valid moves left.
    def has_any_valid_moves(self):
        return len(self.get_all_valid_moves()) > 0

    # Counts the remaining pegs on the board.
    def count_pegs(self):
        total = 0
        for row in self.layout:
            for value in row:
                if value == 1:
                    total += 1
        return total
    
    # Resets the board to its initial state.
    def reset(self):
        self.layout = self.generate_layout()

    def get_cell(self, r, c):
        return self.layout[r][c]


# The following classes represent different board types within the game, which are English, Triange, and Diamond.

# An inherited class from PegBoard that involves the English Board.
class EnglishBoard(PegBoard):
    def validate_size(self, size):
        super().validate_size(size)
        if size < 5:
            raise ValueError("English board size should be at least 5.")

    # Generates the English layout.
    def generate_layout(self):
        dimension = self.size
        arm = dimension // 3
        if arm < 1:
            arm = 1

        layout = []
        for r in range(dimension):
            row = []
            for c in range(dimension):
                if (arm <= r < dimension - arm) or (arm <= c < dimension - arm):
                    row.append(1)
                else:
                    row.append(0)
            layout.append(row)

        center = dimension // 2
        layout[center][center] = 2
        return layout

    def get_directions(self):
        return self.DIRECTIONS

# An inherited class from PegBoard that involves the Diamond Board.
class DiamondBoard(PegBoard):

    # Creates the layout for the Diamond Board.
    def generate_layout(self):
        dimension = self.size
        center = dimension // 2

        layout = []
        for r in range(dimension):
            row = []
            for c in range(dimension):
                if abs(r - center) + abs(c - center) <= center:
                    row.append(1)
                else:
                    row.append(0)
            layout.append(row)

        layout[center][center] = 2
        return layout

    def get_directions(self):
        return self.DIRECTIONS

# An inherited class from PegBoard that involves the Triangle Board.
class TriangleBoard(PegBoard):

    # Creates the layout for the Triangle Board.
    def generate_layout(self):
        n = self.size
        layout = []
        for r in range(n):
            row = [1] * (r + 1)
            layout.append(row)

        layout[0][0] = 2
        return layout

    # Pulls from a different set of directions due to the unique layout of the Triangle Board.
    def get_directions(self):
        return self.TRI_DIRECTIONS

BOARD_TYPES = {
    "english": EnglishBoard,
    "triangle": TriangleBoard,
    "diamond": DiamondBoard,
}

def create_board(board_type, size):
    return BOARD_TYPES[board_type](size)