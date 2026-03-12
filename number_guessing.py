import random

print("Welcome to User vs Computer Guessing Game!")
print("1 - You guess")
print("2 - Computer guesses")

mode = input("Choose mode (1 or 2): ")

if mode == "1":
    number = random.randint(1, 100)
    attempts = 0

    while True:
        guess = int(input("Guess the number (1-100): "))
        attempts += 1

        if guess < number:
            print("Too low!")
        elif guess > number:
            print("Too high!")
        else:
            print(f"You win in {attempts} attempts!")
            break

elif mode == "2":
    print("Think of a number between 1 and 100.")
    low = 1
    high = 100
    attempts = 0

    while True:
        guess = (low + high) // 2
        attempts += 1

        print(f"My guess is {guess}")
        feedback = input("Is it too high (h), too low (l), or correct (c)? ")

        if feedback == "h":
            high = guess - 1
        elif feedback == "l":
            low = guess + 1
        elif feedback == "c":
            print(f"I guessed it in {attempts} tries!")
            break
        else:
            print("Please enter h, l, or c.")
