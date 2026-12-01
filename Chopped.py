# Initialize player scores and game variables
p1_score = 5
p2_score = 5
previous_words = []
round_number = 1

# Main game loop
while p1_score > 0 and p2_score > 0:
    # Determine roles based on round number (Odd = P1, Even = P2)
    if round_number % 2 != 0:
        attacker = "Player 1"
        defender = "Player 2"
    else:
        attacker = "Player 2"
        defender = "Player 1"

    # Get target word from attacker
    print(f"\n--- Round {round_number} ---")
    target_word = input(f"{attacker}, enter target word: ").lower()

    # Check if word was used before
    while target_word in previous_words:
        print("This word has already been used. Choose another.")
        target_word = input(f"{attacker}, enter target word: ").lower()

    previous_words.append(target_word)

    # Define constraints for the defender
    y_letter = target_word[0]
    x_length = len(target_word)

    # Volley Loop
    while True:
        # Prompt defender for a word matching the constraints
        guess = input(f"{defender}, input a {x_length} letter word starting with '{y_letter}': ").lower()

        # Check if guess was used before
        while guess in previous_words:
            print("This word has already been used. Choose another.")
            guess = input(f"{defender}, input a {x_length} letter word starting with '{y_letter}': ").lower()

        # Validation logic
        if (guess[0] == y_letter and
                len(guess) == x_length and
                guess != target_word):

            # Successful match: add to list and swap roles for the next turn in the volley
            print("Match! Roles swapped.")
            previous_words.append(guess)
            attacker, defender = defender, attacker
        else:
            # Mismatch logic: decrease score and end the volley
            print("You’ve been chopped.")
            if defender == "Player 1":
                p1_score -= 1
            else:
                p2_score -= 1

            # Prepare for the next round (alternating the starter)
            round_number += 1
            break

        # End of game
if p1_score == 0:
    print("\nPlayer 1 is now a stump.")
else:
    print("\nPlayer 2 is now a stump.")