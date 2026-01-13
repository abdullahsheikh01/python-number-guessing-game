from InquirerPy import inquirer
from InquirerPy.base.control import Choice
import random
from dataclasses import dataclass


def get_number(range: str):
    num: str = inquirer.number(message=f"Enter Number Between({range})").execute()
    return int(num)


@dataclass
class Differnce:
    too_high: int
    too_low: int


def number_hint_giver(system_number: int, user_number: int, difference: Differnce):
    if system_number > user_number:
        diffrence_of_numbers: int = system_number - user_number
        if diffrence_of_numbers >= difference.too_low:
            print("Too Low!")
        else:
            print("Little Low!")
    else:
        diffrence_of_numbers: int = user_number - system_number
        if diffrence_of_numbers >= difference.too_high:
            print("Too High!")
        else:
            print("Little High!")


def level_loop(start_number: int, end_number: int, best_nums_of_tries: int):
    system_number: int = random.randint(start_number, end_number)
    num_of_tries: int = 0
    while True:
        user_number: int = get_number(f"{start_number} to {end_number}")
        num_of_tries += 1
        if not (user_number == system_number):
            difference_number: int = end_number * 0.4
            number_hint_giver(
                system_number,
                user_number,
                Differnce(difference_number, difference_number),
            )
        else:
            print(f"You have Guessed the Number: {system_number}")
            print("-" * 9)
            print("\n\n")
            if num_of_tries < best_nums_of_tries:
                return num_of_tries
            return best_nums_of_tries


def main():
    best_number_of_tries: int = 100000000000
    is_first_start: bool = True
    prompt: str = ""
    while True:
        if is_first_start:
            prompt = "Hi, Welcome to Abdullah's Number Guessing Game of 2026!"
            is_first_start = False
        else:
            prompt = f"Hi, Welcome to Abdullah's Number Guessing Game of 2026!\nBest tries: {best_number_of_tries}"
        level: str = inquirer.select(
            message=prompt,
            choices=[
                Choice("easy", "Easy(1 to 10)"),
                Choice("medium", "Medium(1 to 100)"),
                Choice("hard", "Hard(1 to 1000)"),
                Choice("exit", "Exit"),
            ],
        ).execute()
        if level == "easy":
            best_number_of_tries = level_loop(1, 10, best_number_of_tries)

        if level == "medium":
            best_number_of_tries = level_loop(1, 100, best_number_of_tries)

        if level == "hard":
            best_number_of_tries = level_loop(1, 1000, best_number_of_tries)

        if level == "exit":
            print("Good Bye! Thanks for Using Abdullah's Number Guessing Game of 2026!")
            break


if __name__ == "__main__":
    main()
