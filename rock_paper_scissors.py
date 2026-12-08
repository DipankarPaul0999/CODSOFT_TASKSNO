import random

def play_game():
    print("--- Rock-Paper-Scissors Game ---")
    options = ["rock", "paper", "scissors"]
    user_score = 0
    computer_score = 0

    while True:
        user_choice = input("\nChoose rock, paper, or scissors (or 'q' to quit): ").lower().strip()
        
        if user_choice == 'q':
            break
        if user_choice not in options:
            print("Invalid choice! Please type rock, paper, or scissors.")
            continue

        computer_choice = random.choice(options)
        print(f"You chose: {user_choice.capitalize()}")
        print(f"Computer chose: {computer_choice.capitalize()}")

        if user_choice == computer_choice:
            print("Result: It's a tie!")
        elif (
            (user_choice == "rock" and computer_choice == "scissors") or
            (user_choice == "scissors" and computer_choice == "paper") or
            (user_choice == "paper" and computer_choice == "rock")
        ):
            print("Result: You win this round!")
            user_score += 1
        else:
            print("Result: Computer wins this round!")
            computer_score += 1

        print(f"Score -> You: {user_score} | Computer: {computer_score}")

    print("\n--- Final Score ---")
    print(f"You: {user_score} | Computer: {computer_score}")
    print("Thanks for playing!")

if __name__ == "__main__":
    play_game()