
# Hangman Game - A simple word guessing game
import random

words = ["apple", "python", "computer", "school", "mobile"]
word = random.choice(words)

guessed = ""
wrong_guesses = 0

while wrong_guesses < 6:
    for letter in word:
        if letter in guessed:
            print(letter, end=" ")
        else:
            print("_", end=" ")
    print()

    if all(letter in guessed for letter in word):
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter one letter only!")
    elif guess in guessed:
        print("Already guessed!")
    else:
        guessed += guess

        if guess in word:
            print("Correct guess!")
        else:
            wrong_guesses += 1
            print("Wrong guess!")
            print("Remaining chances:", 6 - wrong_guesses)

if all(letter in guessed for letter in word):
    print("You Won!")
else:
    print("Game Over!")
    print("The word was:", word)