# Chopped. 
An original Python app game created by Eric Cunningham.

A two-player terminal word game written in Python where players volley words constrained by length, starting letter, and word history until one player runs out of points.

## How to Play

1. **Starting Score & Roles:** Both **Player 1** and **Player 2** start with **5** points. Odd-numbered rounds begin with Player 1 as the **attacker** and Player 2 as the **defender**; even-numbered rounds reverse the starting roles.
2. **Target Word:** At the start of a round, the attacker enters a `target_word` (converted to lowercase) that has not been used earlier in the game.
3. **Volley Constraints:** From `target_word`, the game sets two rules for the volley:
   * Must start with the first letter of `target_word` (`y_letter`)
   * Must match the character length of `target_word` (`x_length`)
   * Must not equal `target_word` itself (`guess != target_word`)
   * Must not have appeared in `previous_words`
4. **Matching & Role Swaps:** If the defender submits a valid word that meets the rules, the game prints `"Match! Roles swapped."`, records the word in `previous_words`, and swaps `attacker` and `defender` so the volley continues back and forth.
5. **Getting Chopped:** If the defender's guess fails any of the match conditions, the game prints `"You’ve been chopped."`, deducts **1** point from the defender, increments `round_number`, and starts the next round.
6. **Winning / Losing:** The game continues while both players have scores above `0`. When a player's score reaches `0`, the game prints `"Player 1 is now a stump."` or `"Player 2 is now a stump."` and ends.

## Running the Game

* **Requirements:** Python 3.x installed.
* **Run from terminal:**
  ```bash
  python Chopped.py
