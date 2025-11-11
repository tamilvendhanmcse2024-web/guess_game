import random

def guess_game():
    print("Welcome to Guess the Number!")
    print("I'm thinking of a number between 1 and 100.")
    number = random.randint(1, 100)
    level = input("Choose difficulty. Type 'easy' or 'hard': ")

    if level == "easy":
        attempts = 10
    else:
        attempts = 5

    while attempts > 0:
        print(f"You have {attempts} attempts left.")
        guess = int(input("Make a guess: "))
        if guess < number:
            print("Too low.")
        elif guess > number:
            print("Too high.")
        else:
            print(f"You got it! The number was {number}.")
            return
        attempts -= 1

    print(f"You've run out of attempts. The number was {number}.")

guess_game()
