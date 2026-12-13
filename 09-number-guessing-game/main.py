import random  # Standard-library random module
secret_number = random.randint(1, 20)  # Generate a hidden number
guess = int(input("Guess a number from 1 to 20: "))  # Read and convert guess
if guess == secret_number:  # Compare values
    print("Correct! You guessed it.")
elif guess < secret_number:  # Check whether guess is too small
    print("Try a higher number. The answer was", secret_number)
else:  # Runs when the guess is too large
    print("Try a lower number. The answer was", secret_number)
