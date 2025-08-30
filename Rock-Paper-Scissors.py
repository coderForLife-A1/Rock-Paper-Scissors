import random

def display_menu():
    print("\n--- Rock, Paper, Scissors ---")
    print("1. Play a round")
    print("2. Show score")
    print("3. Reset score")
    print("4. Exit")

def get_computer_choice():
    return random.choice(['rock', 'paper', 'scissors'])

def get_player_choice():
    while True:
        choice = input("Enter your choice (rock, paper, scissors): ").strip().lower()
        if choice in ['rock', 'paper', 'scissors']:
            return choice
        else:
            print("Invalid input. Please enter 'rock', 'paper', or 'scissors'.")

def determine_winner(player, computer):
    if player == computer:
        return 'tie'
    elif (player == 'rock' and computer == 'scissors') or \
         (player == 'paper' and computer == 'rock') or \
         (player == 'scissors' and computer == 'paper'):
        return 'player'
    else:
        return 'computer'

def play_round(score):
    player_choice = get_player_choice()
    computer_choice = get_computer_choice()
    print(f"Computer chose: {computer_choice}")

    winner = determine_winner(player_choice, computer_choice)
    if winner == 'tie':
        print("It's a tie!")
        score['ties'] += 1
    elif winner == 'player':
        print("You win this round!")
        score['wins'] += 1
    else:
        print("Computer wins this round!")
        score['losses'] += 1
    score['rounds'] += 1

def show_score(score):
    print("\n--- Score ---")
    print(f"Rounds played: {score['rounds']}")
    print(f"Wins: {score['wins']}")
    print(f"Losses: {score['losses']}")
    print(f"Ties: {score['ties']}")

def reset_score(score):
    score['wins'] = 0
    score['losses'] = 0
    score['ties'] = 0
    score['rounds'] = 0
    print("Score has been reset.")

def main():
    score = {'wins': 0, 'losses': 0, 'ties': 0, 'rounds': 0}

    while True:
        display_menu()
        choice = input("Choose an option (1-4): ").strip()
        if choice == '1':
            play_round(score)
        elif choice == '2':
            show_score(score)
        elif choice == '3':
            reset_score(score)
        elif choice == '4':
            print("Thanks for playing! Goodbye.")
            break
        else:
            print("Invalid menu option. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()