import random
print("welcome to the number guessing game")
secret_number = random.randint(1, 100)
print("I have picked a number. Guess the number")

guess = 0
while guess != secret_number:
    guess = int(input("guess a number"))
    if guess == secret_number:
        print("Bravo")
    elif guess < secret_number:
        print("try to go up")
    else:
        print("try to go down!")
        