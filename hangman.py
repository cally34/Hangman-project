import random

word_list = ["guitar", "bass", "drums", "keyboard", "piano"]

print("Welcome to Hangman!")
print("Type begin to begin or exit to quit")

choice = input("Enter choice: ")

if choice == "begin":
    word = random.choice(word_list)
    guessed = ["_"] * len(word)
    lives = 5
    used = []

    print("Game begin! Lives:", lives)
    print("Word:", " ".join(guessed))

    while lives > 0:
        guess = input("Guess a letter or exit: ")

        if guess == "exit":
            print("You exited")
            break

        if guess in used:
            print("Already guessed")
            continue

        used.append(guess)

        if guess in word:
            for i in range(len(word)):
                if word[i] == guess:
                    guessed[i] = guess
            print("Good guess")
        else:
            lives -= 1
            print("Wrong guess. Lives left:", lives)

        print("Word:", " ".join(guessed))

        if "_" not in guessed:
            print("You win! Word was", word)
            break
    else:
        print("Out of lives. Word was", word)

elif choice == "exit":
    print("Goodbye")
else:
    print("Invalid input")
