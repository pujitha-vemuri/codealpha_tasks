
# Hangman Game - A simple word guessing game
import random

words = ["apple", "python", "computer"]
word = random.choice(words)
guessed = ""

while True:
    for letter in word:
        print(letter if letter in guessed else "_", end=" ")
    print()

    if all(letter in guessed for letter in word):
        print("You Won!")
        break

    guess = input("Guess a letter: ").lower()
    guessed += guess