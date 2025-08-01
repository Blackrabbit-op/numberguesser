from random import *

secret_number = randint(0, 100)
attempts = 0

print("Guess the secret number(0-100)")

while True:
    try:
        given_number = int(input("Your guess: "))
        attempts += 1

        if given_number < secret_number:
            print("The secret number is bigger, retry!")
        elif given_number > secret_number:
            print("The secret number is smaller, retry!")
        else:
            print(" Congratulations! You found the secret number in", attempts, "attempts.")
            break

    except ValueError:
        print("Please enter a number.")
