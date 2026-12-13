import random  # Standard-library random module
choices = ["rock", "paper", "scissors"]  # A Python list
player = input("Choose rock, paper or scissors: ").lower()  # lower() normalizes text
computer = random.choice(choices)  # Computer selects a choice
print("Computer chose:", computer)
if player not in choices:  # in checks list membership
    print("Please enter a valid choice.")
elif player == computer:
    print("It's a tie!")
elif (player == "rock" and computer == "scissors") or (player == "paper" and computer == "rock") or (player == "scissors" and computer == "paper"):
    print("You win!")
else:
    print("Computer wins!")
