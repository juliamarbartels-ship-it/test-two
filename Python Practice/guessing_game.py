
# make guessing game

# import packages
from random import randint

# generate random number to be guessed
number = randint(1, 100)

# set initial status (reflects if they want to play)
status = "yes"

while status == "yes":

    # give feedback
    guessed_number = 0                                # impossible number to start with
    guesses = 1                                       # to count guesses
    while guessed_number != number and guesses <= 7:
        guess = input("Guess a number!")
        guessed_number = int(guess)
        if guessed_number == number:
            print("Correct! Yay!")
        elif guessed_number > number:
            print("Too high!")
        elif guessed_number < number:
            print("Too low!")
        guesses = guesses + 1

    # check if they lost, or count guesses
    if guesses <= 7:
        print(f"You took {guesses} guesses!")
    else:
        print("Game over! You lost!")

    # ask if they want to play again (update status)
    status = input("Do you want to play again? (yes/no)")
    if status == "no":
        print("Thanks for playing!")
    elif status == "yes":
        print("Ok, here we go!")
    else:
        print("I don't know what you mean. End of game.")
