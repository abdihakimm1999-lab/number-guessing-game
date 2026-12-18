import random


def read_guess(prompt="Guess a number between 1 and 100: "):
    while True:
        try:
            guess = int(input(prompt))
        except (TypeError, ValueError):
            print("Please enter a whole number.")
            continue

        if 1 <= guess <= 100:
            return guess
        print("Please enter a number between 1 and 100.")


def play():
    secret_number = random.randint(1, 100)
    print("Welcome to the number guessing game!")
    print("I have picked a number between 1 and 100.")

    attempts = 0
    while True:
        guess = read_guess("Your guess: ")
        attempts += 1
        if guess == secret_number:
            print(f"Bravo! You found it in {attempts} attempt(s).")
            return attempts
        if guess < secret_number:
            print("Try to go up.")
        else:
            print("Try to go down.")


if __name__ == "__main__":
    play()
        