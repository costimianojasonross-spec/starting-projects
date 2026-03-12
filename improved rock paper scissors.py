import random

choices = ["rock", "paper", "scissors"]
computer = random.choice(choices)
player = input("Enter rock, paper, or scissors: ").lower()

match (player, computer):
    case (p, c) if p == c:
        print(f"Both chose {p}. Tie!")
    case ("rock", "scissors") | ("paper", "rock") | ("scissors", "paper"):
        print(f"{player} smashes {computer}. You win!")
    case _:
        print(f"{computer} beats {player}. You lose!")
