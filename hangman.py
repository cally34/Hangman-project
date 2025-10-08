# Hangman Game
# This program lets the user play a simple Hangman game.
# The player will guess letters to find out the hidden word.
# The player loses if lives reach 0.

import random  # Import random module to choose random word

# List of possible words for the game
word_list = ["guitar", "bass", "drums", "keyboard", "piano"]

# Introduction message
print("Welcome to Hangman!")
print("Type begin to begin or exit to quit")

# Ask user for input to start or exit the game
choice = input("Enter choice: ")

# If user chooses to begin
if choice == "begin":
    # Randomly select a word from the list
    word = random.choice(word_list)
    # Create a list of underscores to represent unguessed letters
    guessed = ["_"] * len(word)
    # Set player's lives
    lives = 5
    # Keep track of letters already guessed
    used = []

    print("Game begin! Lives:", lives)
    print("Word:", " ".join(guessed))  # Show underscores for each letter

    # Game loop runs while player still has lives
    while lives > 0:
        # Ask player to guess a letter or exit
        guess = input("Guess a letter or exit: ")

        # If user wants to quit
        if guess == "exit":
            print("You exited")
            break

        # If user already guessed the letter
        if guess in used:
            print("Already guessed")
            continue  # Skip to next iteration

        # Add guessed letter to the used list
        used.append(guess)

        # If guessed letter is in the word
        if guess in word:
            # Replace underscores with the correct letter
            for i in range(len(word)):
                if word[i] == guess:
                    guessed[i] = guess
            print("Good guess")
        else:
            # If wrong guess, reduce life by 1
            lives -= 1
            print("Wrong guess. Lives left:", lives)

        # Show current progress of guessed word
        print("Word:", " ".join(guessed))

        # If there are no more underscores, player wins
        if "_" not in guessed:
            print("You win! Word was", word)
            break
    else:
        # If loop ends and no lives left
        print("Out of lives. Word was", word)

# If user chooses to exit before starting
elif choice == "exit":
    print("Goodbye")

# If user enters something else
else:
    print("Invalid input")
