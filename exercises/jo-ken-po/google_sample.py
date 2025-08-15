import random


def get_computer_move():
    """
    Randomly selects a move for the computer.
    """
    moves = ["rock", "paper", "scissors"]
    return random.choice(moves)


def get_player_move():
    """
    Prompts the player for their move and validates the input.
    """
    while True:
        player_move = input("Rock, paper, or scissors? ").lower()
        if player_move in ["rock", "paper", "scissors"]:
            return player_move
        else:
            print("Invalid move. Please try again.")


def determine_winner(player_move, computer_move):
    """
    Determines the winner based on the player's and computer's moves.
    """
    if player_move == computer_move:
        return "It's a tie!"
    elif (
        (player_move == "rock" and computer_move == "scissors")
        or (player_move == "paper" and computer_move == "rock")
        or (player_move == "scissors" and computer_move == "paper")
    ):
        return "You win!"
    else:
        return "Computer wins!"


def play_round():
    """
    Plays a single round of Jo Ken Po.
    """
    player_move = get_player_move()
    computer_move = get_computer_move()
    print(f"You chose: {player_move}")
    print(f"Computer chose: {computer_move}")
    result = determine_winner(player_move, computer_move)
    print(result)
    return result


def play_game(rounds=3):
    """
    Plays a specified number of rounds of Jo Ken Po.
    """
    player_wins = 0
    computer_wins = 0
    ties = 0

    for i in range(rounds):
        print(f"\nRound {i + 1}:")
        result = play_round()
        if "You win" in result:
            player_wins += 1
        elif "Computer wins" in result:
            computer_wins += 1
        else:
            ties += 1

    print("\n--- Game Over ---")
    print(f"Player wins: {player_wins}")
    print(f"Computer wins: {computer_wins}")
    print(f"Ties: {ties}")

    if player_wins > computer_wins:
        print("Final Result: You are the overall winner!")
    elif computer_wins > player_wins:
        print("Final Result: The computer is the overall winner!")
    else:
        print("Final Result: It's a tie game!")


if __name__ == "__main__":
    play_game()
