import random

# list for rock paper scissors

game = ["rock", "paper", "scissor"]

# rock paper scissors picker computer's choice
computer_choice = random.choice(game)

# rock paper scissors picker user's choice
user_choice = input("rock, paper, scissor?").lower().strip()

if user_choice == computer_choice:
        print("It's a tie! try again!")

elif user_choice == "rock" and computer_choice == "paper":
        print(f"You lose because {computer_choice} beat {user_choice}!")

elif user_choice == "paper" and computer_choice == "scissor":
        print(f"You lose because {computer_choice} beat {user_choice}!")

elif user_choice == "scissor" and computer_choice == "rock":
        print(f"You lose because {computer_choice} beat {user_choice}!")

elif user_choice == "scissor" and computer_choice == "paper":
        print(f"You win because {user_choice} beat {computer_choice}!")

elif user_choice == "rock" and computer_choice == "scissor":
        print(f"You win because {user_choice} beat {computer_choice}!")

elif user_choice == "paper" and computer_choice == "rock":
        print(f"You win because {user_choice} beat {computer_choice}!")

elif user_choice != computer_choice:
        print("its a rock, paper, scissor game! your input must be one of rock, paper, scissor.")

else:
        print("Thank you for playing!")
