import random
import time

def main() -> None:
    print("Welcome to the Number Guessing Game! I'm thinking of a number between 1 and 100.")
    result, difficulty_choice = difficulty_select()
    print(f"Great you have selected the {difficulty_choice} level and you have {result} chances to guess the number.")
    print("Let's start the game!")
    game(result)

def calculate_time(starttime) -> float:
    endtime: float = time.perf_counter()
    totaltime: float = endtime - starttime
    rounded_time: float = round(totaltime, 2)
    return rounded_time

def difficulty_select() -> tuple[int, str]:
    print("Please select the difficulty level: \n1. Easy (10 chances) \n2. Medium (5 chances) \n3. Hard (3 chances)")
    difficulty_choice = str(input(f"Enter your choice (easy, medium or hard): "))
    
    if difficulty_choice == "easy":
        return 10, difficulty_choice
    elif difficulty_choice == "medium":
        return 5, difficulty_choice
    elif difficulty_choice == "hard":
        return 3, difficulty_choice
    else: 
        print("Invalid choice. Please try again.")
        return difficulty_select()


def game(result) -> None:
    random_number = random.randint(1, 100)
    starttime = time.perf_counter()   
    for i in range(result):
        try: 
            guess: int = int(input("Enter your guess: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if int(guess) == random_number:
            time_result: float = calculate_time(starttime)
            print(f"You got it! The number was {random_number}. You did it in {time_result} seconds")
            break
        elif int(guess) > random_number:
            print("Too high!")
        else:
            print("Too low!")
    
    if guess != random_number:
        time_result: float = calculate_time(starttime)
        choice: str = str(input("You lost! If you want to play again, write 'yes', else the game ends: ")).lower()
        if choice == "yes":
            main()
        else:
            print(f"Goodbye!, fyi the number was {random_number} and you did it in {time_result} seconds")
    else:
        choice: str = str(input("If you want to play again, write 'yes', else the game ends: ")).lower()
        if choice == "yes":
            main()
        else:
            print("Goodbye!")



if __name__ == '__main__':
    main()