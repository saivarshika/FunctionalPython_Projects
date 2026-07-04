import random

secret_number = random.randint(1, 100)
attempts = 0

while True:

    guess = int(input("Guess a number: "))
    attempts += 1

    if guess == secret_number:
        print("Correct!")
        print("Attempts:", attempts)
        break

    elif guess > secret_number:
        print("Too High!")

    else:
        print("Too Low!")