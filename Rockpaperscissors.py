import random

while True:
    user_action = input("Choose Rock, Paper, or Scissors: ")
    possible_actions = ["Rock", "Paper", "Scissors" ]
    computer_action = random.choice(possible_actions)
    print(f"You: {user_action} | Computer: {computer_action}")

    if user_action == computer_action:
        print("It's a tie!")
    elif user_action == "Rock":
        if computer_action == "Scissors":
            print("Rock smashes Scissors! You win!")
        else:
            print("Paper covers Rock! You win!")
    elif user_action == "Paper":
        if computer_action == "Rock":
            print("Scissors cuts paper! You lose.")
    elif user_action == "Scissors":
        if computer_action == "Paper":
            print("Scissors cuts paper! You win!")
        else:
            print("Rock smashem scissors! You lose.")

    play_again = input("Play again? (y/n):")
    if play_again != "y":
        break