
import random

# List of 5 words
words = ["APPLE", "MANGO", "TIGER", "PYTHON", "ROBOT"]

# Select a random word
secret_word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Count incorrect guesses
wrong_guesses = 0
max_guesses = 6

print("Welcome to Hangman Game!")
print("Guess the hidden word one letter at a time.")

# Main game loop
while wrong_guesses < max_guesses:

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Wrong guesses:", wrong_guesses)
    print("Remaining chances:", max_guesses - wrong_guesses)

    guess = input("Enter a letter: ").strip().upper()

    # Check input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue

    # Check repeated guesses
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    # Check whether the letter is correct
    if guess in secret_word:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")

    # Check whether the player has won
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter
        else:
            display_word += "_"

    if "_" not in display_word:
        print("\nCongratulations! You guessed the word:", secret_word)
        break

# Check whether the player lost
if wrong_guesses == max_guesses:
    print("\nGame Over!")
    print("The correct word was:", secret_word) 
