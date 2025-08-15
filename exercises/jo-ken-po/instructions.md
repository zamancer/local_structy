# Jo Ken Po Card Game

At the start of the game, a random number of cards between 10 and 300 is drawn. These cards are shuffled and places face up in a sequence, from the first to the last card. One ash turn, a player has two options: Choose the first card of the sequence, removing it from the sequence. Skills the first card and choose the next one, removing both the first and second cards from the sequence. The two selected cards are then compares.

If exactly two cards are left, the first player must choose the second-to-last, and the second player takes the last one. When there is one card in the sequence and it is the second player’s turn, that player must play the last card of the sequence.

Important: We are given a deck as a parameter.

> Note: this instructions might ot be complete, as they represent a brain dump from a recent interview.

## Google implementation

The Jo Ken Po (Rock, Paper, Scissors) card game can be implemented with several coding approaches. A basic implementation could involve defining the game logic using functions to represent each player's move and determining the winner. More advanced versions could include GUI elements for a visual representation, or even incorporate a learning algorithm for a computer opponent.

You can see a Python example demonstrating the core logic in the google_sample.py file.

**Key improvements and explanations**:

- Clear Function Definitions:
  The code is well-organized with separate functions for each part of the game: getting player and computer moves, determining the winner, and playing a round.
- Input Validation:
  The get_player_move function includes input validation to ensure the player enters a valid move.
- Concise Logic:
  The determine_winner function uses a clear and concise way to compare moves.
- Game Loop:
  The play_game function manages the rounds, keeping track of scores and declaring the overall winner.
- Readability:
  Meaningful variable names and comments enhance the readability of the code.
- User Experience:
  The game provides feedback to the user at each step, including their choice, the computer's choice, and the round result.
- Extensibility:
  The modular structure makes it easy to add features like score tracking, different game modes, or a graphical interface.

This example provides a solid foundation for a Jo Ken Po game and can be further customized to meet specific requirements.
