import random  # Import random module to let computer choose randomly

# Store all possible choices in a list
choices = ["rock", "paper", "scissors"]

# Ask the user to enter a choice
user = input("Choose Rock, Paper, or Scissors: ").lower()

# Computer randomly selects one choice from the list
computer = random.choice(choices)

# Display choices
print("\n----- RESULT -----")
print("You chose     :", user)
print("Computer chose:", computer)

# Check for draw
if user == computer:
    print("🤝 It's a Draw!")

# Check all winning conditions for the user
elif (user == "rock" and computer == "scissors") or \
     (user == "paper" and computer == "rock") or \
     (user == "scissors" and computer == "paper"):

    print("🎉 You Win!")

# Remaining cases mean computer wins
else:
    print("💻 Computer Wins!")