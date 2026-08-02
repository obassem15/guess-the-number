import random as rm

LOW, HIGH = 1, 100
MAX_TRIES = 7

num = rm.randrange(LOW, HIGH + 1)

print(f"Guess a number between {LOW} and {HIGH}")
print(f"You have {MAX_TRIES} tries. Good luck!\n")

tries = 0
guessed_numbers = []

while True:

    guess_input = input("Guess the number: ").strip()

    if not guess_input.lstrip('-').isdigit():
        print(" Please enter a valid whole number.\n")
        continue

    guess = int(guess_input)

    if guess < LOW or guess > HIGH:
        print(f"  Number must be between {LOW} and {HIGH}.\n")
        continue

    if guess in guessed_numbers:
        print(f"  You already tried {guess}. Pick a new number.\n")
        continue

    guessed_numbers.append(guess)
    tries += 1
    remaining = MAX_TRIES - tries

    if guess == num:
        print(f"\n You win! The number was {num}.")
        print(f"Solved in {tries} tries.")
        break

    elif guess > num:
        print(f" Too high! ({remaining} tries left)\n")

    else:
        print(f" Too low! ({remaining} tries left)\n")

    if tries >= MAX_TRIES:
        print(f"\n Out of tries! The number was {num}.")
        break