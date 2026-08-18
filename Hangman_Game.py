import random

# List of 5 predefined words
words = ["python", "computer", "hangman", "program", "keyboard"]

# Randomly choose a word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Number of incorrect guesses allowed
incorrect_guesses = 0
max_guesses = 6

print("=== Welcome to Hangman ===")

while incorrect_guesses < max_guesses:
    display_word = ""

    # Display guessed letters and underscores
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check if player has guessed the whole word
    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word:", word)
        break

    # Get player's guess
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in word:
        print("Correct!")
    else:
        incorrect_guesses += 1
        print("Wrong!")
        print("Incorrect guesses:", incorrect_guesses, "/", max_guesses)

# If player loses
if incorrect_guesses == max_guesses:
    print("\n😢 Game Over!")
    print("The correct word was:", word)