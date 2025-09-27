import random

while True:
    options = ["rock", "paper", "scissors"]
    computer = random.choice(options)
    print("\n🎮 New game started! Choose '🪨 rock', '📰 paper', '✂️ scissors'.")
    
    while True:
        user = input("Enter your choice (rock, paper, scissors): ").lower()
        if user not in options:
            print("Invalid input. Please choose 'rock', 'paper', or 'scissors'.")
            continue
            
        if (user == "rock" and computer == "scissors") or \
           (user == "scissors" and computer == "paper") or \
           (user == "paper" and computer == "rock"):
            print(f"🎉 Congrats! You win!! 🎉\nComputer chose {computer} and you chose {user}")
            break
            
        elif user == computer:
            print(f"🤝It's a tie! 🤝\nComputer chose {computer} and you chose {user}")
            break
            
        else:
            print(f"🥲 You lose! 🥹\nComputer chose {computer} and you chose {user}")
            break
    
    replay_game = input("Do you want to play again? (Yes/no): ").lower()
    if replay_game not in ["yes", "y"]:
        print("Thanks for playing 👋🏻")
        break 