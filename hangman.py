import random

words = ["python", "computer", "keyboard", "internet", "mouse"]
word = random.choice(words)
guessed = []
attempts = 6

print("Welcome to Hangman!")

while attempts > 0:
    display = ""
    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "
    print("Word:", display)
    print("Attempts left:", attempts)
    if "_" not in display:
        print("You WIN! Word was:", word)
        break
    guess = input("Guess a letter: ").lower()
    if guess in word:
        print("Correct!")
        guessed.append(guess)
    else:
        print("Wrong!")
        guessed.append(guess)
        attempts -= 1

if attempts == 0:
    print("Game Over! Word was:", word)