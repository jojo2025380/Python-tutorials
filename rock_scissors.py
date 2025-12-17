# Start
# Welcome
# Ask player to choose between r, p, s | If choice is valid then continue else print invalid and start the game again
# Computer choose randomly from r p s
# if they match tie
# else rules apply:

import secrets

print("Welcome to Rock Paper Scissors!")
choices = ["rock", "paper", "scissors"]
player_choice = input ("Enter your choice (rock, paper, scissors):")


if player_choice not in choices:
    print('Invalid choice! Please run the game again and choose rock, paper, or scissors')
else:
    computer_choice = secrets.choice(choices)
    
    print("You chose: ", player_choice)
    print("Computer choose: ", computer_choice)
    
    if player_choice . lower() == computer_choice:
        print("It's a tie!")
    elif (
        (player_choice.lower() == 'rock' and computer_choice == 'scissors') or
        (player_choice.lower() == 'paper' and computer_choice == 'rock') or
        (player_choice == 'scissors' and computer_choice == 'paper')
    ):
        print('You win')
    else:
        print("You lose!")
        