import random

def get_valid_guess():
    while True:
        try:
            return int(input("Enter an integer between 1 and 100: "))
        except ValueError:
            print("That's not a valid integer, try again.")

secret_number = random.randint(1, 100)
attempts = 0

while True:
    guess = get_valid_guess()
    attempts += 1

    if guess == secret_number:
        print(f"You guessed the number in {attempts} attempts!")
        break
    elif guess < secret_number:
        print(f"The number is greater than {guess}")
    else:
        print(f"The number is less than {guess}")











