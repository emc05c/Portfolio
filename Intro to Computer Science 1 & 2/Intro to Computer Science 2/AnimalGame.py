# Author: Eric Cunningham
# GitHub username: emc05c
# Date: 6/6/2026
# Description: Portfolio Project AnimalGame board game framework.
#              Includes the definition of the AnimalGame orchestration class
#              and polymorphic piece logic with fully private data members.


class Piece:
    """An abstract base class representing a generic game piece.

    All data members are strictly private and initialized via the constructor."""

    def __init__(self, owner):
        """Initializes the base piece with its private owner."""
        self._owner = owner

    def get_owner(self):
        """Returns the owner of the piece ('TANGERINE' or 'AMETHYST')."""
        return self._owner

    def is_valid_move(self, start, end, board):
        """Abstract template method to evaluate if a move is fundamentally valid."""
        pass


class Beluga(Piece):
    """Represents a Beluga piece.

    Profile: Orthogonal 2 (Jumping) OR Diagonal 1."""

    def __init__(self, owner):
        """Initializes a Beluga piece with an owner."""
        super().__init__(owner)

    def is_valid_move(self, start, end, board):
        """Validates Beluga rules: Exactly 2 squares orthogonally (jumping) or exactly 1 square diagonally."""
        r_start, c_start = start
        r_end, c_end = end
        row_diff, col_diff = abs(r_end - r_start), abs(c_end - c_start)

        # Orthogonal jump of exactly 2
        if (row_diff == 2 and col_diff == 0) or (row_diff == 0 and col_diff == 2):
            return True

        # Alternative: exactly 1 diagonal
        if row_diff == 1 and col_diff == 1:
            return True

        return False


class Axolotl(Piece):
    """Represents an Axolotl piece.

    Profile: Diagonal 1 (Jumping) or Orthogonal 1."""

    def __init__(self, owner):
        """Initializes an Axolotl piece with an owner."""
        super().__init__(owner)

    def is_valid_move(self, start, end, board):
        """Validates Axolotl rules: Exactly 1 square diagonally or exactly 1 square orthogonally."""
        r_start, c_start = start
        r_end, c_end = end
        row_diff, col_diff = abs(r_end - r_start), abs(c_end - c_start)

        # Exactly 1 diagonal
        if row_diff == 1 and col_diff == 1:
            return True

        # Alternative: exactly 1 orthogonal
        if (row_diff == 1 and col_diff == 0) or (row_diff == 0 and col_diff == 1):
            return True

        return False


class Wombat(Piece):
    """Represents a Wombat piece.

    Profile: Diagonal 3 (Sliding) or Orthogonal 1."""

    def __init__(self, owner):
        """Initializes a Wombat piece with an owner."""
        super().__init__(owner)

    def is_valid_move(self, start, end, board):
        """Validates Wombat rules: Up to 3 squares diagonally (sliding) or exactly 1 square orthogonally."""
        r_start, c_start = start
        r_end, c_end = end
        row_diff, col_diff = abs(r_end - r_start), abs(c_end - c_start)

        # Diagonal sliding up to 3
        if row_diff == col_diff and 1 <= row_diff <= 3:
            return True

        # Alternative: exactly 1 orthogonal
        if (row_diff == 1 and col_diff == 0) or (row_diff == 0 and col_diff == 1):
            return True

        return False


class Quokka(Piece):
    """Represents a Quokka piece (The Critical Game Piece).

    Profile: Orthogonal 4 (Sliding) OR Diagonal 1."""

    def __init__(self, owner):
        """Initializes a Quokka piece with an owner."""
        super().__init__(owner)

    def is_valid_move(self, start, end, board):
        """Validates Quokka rules: Up to 4 squares orthogonally (sliding) or exactly 1 square diagonally."""
        r_start, c_start = start
        r_end, c_end = end
        row_diff, col_diff = abs(r_end - r_start), abs(c_end - c_start)

        # Orthogonal sliding up to 4
        if ((row_diff > 0 and col_diff == 0) or (row_diff == 0 and col_diff > 0)) and (row_diff + col_diff <= 4):
            return True

        # Alternative: exactly 1 diagonal
        if row_diff == 1 and col_diff == 1:
            return True

        return False


class AnimalGame:
    """The controller class for managing the Animal Game state and rules."""

    def __init__(self):
        """Initializes game state variables and builds the symmetric initial board layout."""
        self._board = {}
        self._current_turn = 'TANGERINE'
        self._game_state = 'UNFINISHED'

        # Symmetric board starting configuration layout (columns a-g)
        layout = [Beluga, Axolotl, Wombat, Quokka, Wombat, Axolotl, Beluga]

        # Row 1 (index 0) for TANGERINE, Row 7 (index 6) for AMETHYST
        for col_idx, piece_class in enumerate(layout):
            self._board[(0, col_idx)] = piece_class('TANGERINE')
            self._board[(6, col_idx)] = piece_class('AMETHYST')

    def get_game_state(self):
        """Returns 'UNFINISHED', 'TANGERINE_WON', or 'AMETHYST_WON'."""
        return self._game_state

    def _convert_coordinates(self, position_string):
        """Converts algebraic text notation strings to 0-indexed internal tuple markers."""
        col_map = {'a': 0, 'b': 1, 'c': 2, 'd': 3, 'e': 4, 'f': 5, 'g': 6}
        col = col_map[position_string[0]]
        row = int(position_string[1]) - 1
        return (row, col)

    def _is_path_clear(self, start, end):
        """Scans intermediate squares between start and end coordinates to check for obstacles."""
        r_start, c_start = start
        r_end, c_end = end
        step_r = 0 if r_start == r_end else (1 if r_end > r_start else -1)
        step_c = 0 if c_start == c_end else (1 if c_end > c_start else -1)

        curr_r = r_start + step_r
        curr_c = c_start + step_c

        while (curr_r, curr_c) != (r_end, c_end):
            if (curr_r, curr_c) in self._board:
                return False
            curr_r += step_r
            curr_c += step_c

        return True

    def make_move(self, square_from, square_to):
        """Validates and executes an algebraic board move sequence."""
        if self._game_state != 'UNFINISHED':
            return False

        start_coords = self._convert_coordinates(square_from)
        end_coords = self._convert_coordinates(square_to)

        if start_coords not in self._board:
            return False

        moving_piece = self._board[start_coords]

        if moving_piece.get_owner() != self._current_turn:
            return False

        if end_coords in self._board and self._board[end_coords].get_owner() == self._current_turn:
            return False

        if not moving_piece.is_valid_move(start_coords, end_coords, self._board):
            return False

        # Validate sliding paths for Wombats and Quokkas
        if isinstance(moving_piece, (Wombat, Quokka)):
            row_diff = abs(end_coords[0] - start_coords[0])
            col_diff = abs(end_coords[1] - start_coords[1])
            if row_diff > 1 or col_diff > 1:
                if not self._is_path_clear(start_coords, end_coords):
                    return False

        # Check for game-ending Quokka capture
        target_piece = self._board.get(end_coords)
        if target_piece is not None and isinstance(target_piece, Quokka):
            if self._current_turn == 'TANGERINE':
                self._game_state = 'TANGERINE_WON'
            else:
                self._game_state = 'AMETHYST_WON'

        # Complete the move transition
        del self._board[start_coords]
        self._board[end_coords] = moving_piece

        # Alternate turns if the game continues
        if self._game_state == 'UNFINISHED':
            self._current_turn = 'AMETHYST' if self._current_turn == 'TANGERINE' else 'TANGERINE'

        return True

    def print_board(self):
        """Prints a grid layout tracking piece locations on stdout."""
        columns = ['a', 'b', 'c', 'd', 'e', 'f', 'g']
        print("\n   " + "   ".join(columns))
        print(" +" + "---+" * 7)
        for row in range(6, -1, -1):
            row_str = f"{row + 1}|"
            for col in range(7):
                piece = self._board.get((row, col))
                if piece:
                    owner_char = 'T' if piece.get_owner() == 'TANGERINE' else 'A'
                    piece_name = piece.__class__.__name__[:2]
                    row_str += f"{owner_char}{piece_name}|"
                else:
                    row_str += "   |"
            print(row_str)
            print(" +" + "---+" * 7)
