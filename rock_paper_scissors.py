import random
#counters
user_wins = 0
computer_wins =0
draws = 0
choices = {
    "r": "rock",
     "p": "paper",
      "s": "scissors"
}
print("ROCK PAPER SCISSORS GAME")
print("========================")
print("r = Rock")
print("p = Paper")
print("s = Scissors")
print("q = Quit")
print()
while True:
    user_input = input("Enter your choice(r/p/s/q):").lower()
    # Quit Game
    if user_input == "q":
        break
    # Validate Choice
    if user_input not in choices:
        print("Invalid choice! Please enter r,p,s or q. \n")
        continue
    user_choice = choices[user_input]
    computer_choice = random.choice(list(choices.values()))
    print(f"\nYou chose: {user_choice}")
    print(f"\nComputer chose: {computer_choice}")
    # Determine Winner
    if user_choice == computer_choice:
        print("Result: You chose the same choice, its a draw!")
        draws += 1
    elif(user_choice == "rock" and computer_choice == "scissors") or(user_choice == "paper" and computer_choice == "rock") or (user_choice == "scissors" and computer_choice == "paper"):
        print("Result: you won this round!")
        user_wins += 1
    else:
        print("Result: i won this round! ")
        computer_wins += 1
        print("\nCurrent Score: ")
        print(f"You: {user_wins}")
        print(f"Computer: {computer_wins}")
        print(f"Draws: {draws}")
        print("_" * 30)
        # Final Results
print("\n============================")
print("           FINAL RESULTS")
print(f"You Wins: {user_wins}")
print(f"Computer Wins: {computer_wins}")
print(f"Draws: {draws}")
        # Announce overall winner
if user_wins > computer_wins:
            print("\nCONGRATULATIONS! You are the overral winner")
elif computer_wins > user_wins:
            print("YOU LOST! The computer is the overral winner")
else: 
            print("\nThe game ended in a draw!")
print("\nTHANK YOU FOR PLAYING.GOODBYE!")




