# AnimalGame

An object-oriented board game framework in Python for two players (`TANGERINE` and `AMETHYST`) on a 7x7 grid using algebraic coordinates (`a1` through `g7`), polymorphic piece movement rules, path-clearance validation, and win-on-Quokka-capture mechanics.

## Board & Setup

* **Grid & Coordinates:** A 7x7 board with columns `a`–`g` (left to right) and rows `1`–`7` (bottom to top), converted internally to `(row, col)` indices from `0` to `6`.
* **Starting Layout:** Each side starts with 7 pieces arranged symmetrically across columns `a`–`g`:
  * **Row 1 (`a1`–`g1`):** `TANGERINE` pieces (`Beluga`, `Axolotl`, `Wombat`, `Quokka`, `Wombat`, `Axolotl`, `Beluga`)
  * **Row 7 (`a7`–`g7`):** `AMETHYST` pieces (`Beluga`, `Axolotl`, `Wombat`, `Quokka`, `Wombat`, `Axolotl`, `Beluga`)
* **Turn Order:** `TANGERINE` moves first, alternating turns with `AMETHYST` after each valid move while the game state is `'UNFINISHED'`.
* **Winning Condition:** Capturing the opponent's `Quokka` immediately sets the game state to `'TANGERINE_WON'` or `'AMETHYST_WON'` and ends play.

## Piece Movement Profiles

All pieces inherit from `Piece` and store `_owner` and `is_valid_move(start, end, board)` logic:

| Piece | Orthogonal Movement | Diagonal Movement | Path Clearance |
| :--- | :--- | :--- | :--- |
| **Beluga** | Exactly 2 squares (jumping) | Exactly 1 square | Jumps over intermediate pieces |
| **Axolotl** | Exactly 1 square | Exactly 1 square | Single-step move |
| **Wombat** | Exactly 1 square | 1 to 3 squares (sliding) | Must have a clear path when sliding > 1 square |
| **Quokka** | 1 to 4 squares (sliding) | Exactly 1 square | Must have a clear path when sliding > 1 square |

## Usage Example

```python
from animal_game import AnimalGame  # Replace with your module filename if not __main__

game = AnimalGame()
game.print_board()

if game.make_move("b1", "c2"):
    print("Move succeeded. State:", game.get_game_state())

game.print_board()
