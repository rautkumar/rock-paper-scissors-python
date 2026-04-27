import random

def get_computer_choice():
    choices = ["rock", "paper", "scissors"]
    return random.choice(choices)

def get_winner(user, computer):
    if user == computer:
        return "draw"
    elif (
        (user == "rock" and computer == "scissors") or
        (user == "paper" and computer == "rock") or
        (user == "scissors" and computer == "paper")
    ):
        return "user"
    else:
        return "computer"

def play_game():
    user_score = 0
    computer_score = 0

    print("=== Rock Paper Scissors Game ===")
    print("Type: rock, paper, scissors")
    print("Type 'exit' to quit\n")

    while True:
        user_choice = input("Enter your choice: ").lower()

        if user_choice == "exit":
            print("\nGame Over!")
            print(f"Final Score -> You: {user_score} | Computer: {computer_score}")
            break

        if user_choice not in ["rock", "paper", "scissors"]:
            print("Invalid choice! Try again.\n")
            continue

        computer_choice = get_computer_choice()

        print(f"Computer chose: {computer_choice}")

        result = get_winner(user_choice, computer_choice)

        if result == "draw":
            print("It's a draw!\n")
        elif result == "user":
            print("You win this round!\n")
            user_score += 1
        else:
            print("Computer wins this round!\n")
            computer_score += 1

        print(f"Score -> You: {user_score} | Computer: {computer_score}\n")

play_game()