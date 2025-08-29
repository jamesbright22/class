import random

# Create a list of 5 color names
colors = ["red", "blue", "green", "yellow", "purple"]

# Randomly pick one color from the list
secret_color = random.choice(colors)

# Set the number of attempts
attempts = 3

print("🎨 Welcome to the Color Guess Game!")
print("I'm thinking of one of these colors:", ', '.join(colors))
print(f"You have {attempts} attempts to guess it correctly.\n")


# Game loop
while attempts > 0:
    guess = input("Guess the color: ").strip().lower()

    if guess == secret_color:
        print("🎉 Congratulations! You guessed it right.")
        break
    else:
        attempts -= 1
        if attempts > 0:
            print(f"❌ Wrong guess. Try again! Attempts left: {attempts}")
        else:
            print(f"😞 Out of attempts. The correct color was '{secret_color}'.")
