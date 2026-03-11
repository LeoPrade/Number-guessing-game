# Number Guessing Game 🎯

A simple CLI-based number guessing game written in Python, where the computer randomly selects a number and the player has to guess it within a limited number of attempts.

## Features

- 3 difficulty levels: Easy, Medium, and Hard
- Timer to track how long it takes to guess the number
- Input validation to handle invalid entries
- Option to play multiple rounds

## How to Play

1. Run the game:
   ```bash
   python game.py
   ```

2. Select a difficulty level:
   | Level  | Chances |
   |--------|---------|
   | Easy   | 10      |
   | Medium | 5       |
   | Hard   | 3       |

3. Guess the number between 1 and 100. After each guess, you will be told if the number is **higher** or **lower**.

4. Win by guessing the correct number before running out of chances!

## Example Output

```
Welcome to the Number Guessing Game!
I'm thinking of a number between 1 and 100.

Please select the difficulty level:
1. Easy (10 chances)
2. Medium (5 chances)
3. Hard (3 chances)

Enter your choice (easy, medium or hard): medium

Great you have selected the medium level and you have 5 chances to guess the number.
Let's start the game!

Enter your guess: 50
Too high!

Enter your guess: 25
Too low!

Enter your guess: 35
You got it! The number was 35. You did it in 8.42 seconds
```

## Requirements

- Python 3.10+
- No external dependencies

## Project Structure

```
├── game.py       # Main game logic
└── README.md     # Project documentation
```
