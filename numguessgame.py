import random
print("Welcome to the Number Guessing Game!")

number = random.randint(1,10)
guess = int(input("Guess a number between 1 and 10: "))

while guess != number:
    if guess > number:
        print("Too high!")
    elif guess < number:
        print("Too low!")

    guess = int(input("Try again: "))

print(f"You guessed the number {number}!")