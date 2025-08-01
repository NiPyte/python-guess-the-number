import random


MIN_NUMBER = 1
MAX_NUMBER = 100
YES_NO = ["yes", "no"]


def wrong_value_message():
    print("You entered a wrong value. Try again.")


def ask_for_another_game() -> str:
    while True:
        play_again = input("Do you want to play again? (yes/no)\n").lower().strip()
        if play_again in YES_NO:
            break
        wrong_value_message()
    return play_again


def ordinal(attempt: int) -> str:
    if 10 <= attempt % 100 <= 20:
        suffix = "th"
    else:
        last_digit = attempt % 10
        if last_digit == 1:
            suffix = "st"
        elif last_digit == 2:
            suffix = "nd"
        elif last_digit == 3:
            suffix = "rd"
        else:
            suffix = "th"
    return f"{attempt}{suffix}"


def check_guess(counter: int, target_number: int, user_number: int) -> tuple[bool, str]:
    if target_number == user_number and counter == 1:
        return True, "One hell of a guess! You did it on your FIRST try. You won."
    elif target_number == user_number:
        return True, f"Yeah, now it's correct! You did it on your {ordinal(counter)} try. You won."
    else:
        if user_number < target_number:
            return False, "Not this time, try something bigger."
        else:
            return False, "Not this time, try something smaller."


def get_user_number() -> int:
    while True:
        user_number = input(f"Enter your guess ({MIN_NUMBER} - {MAX_NUMBER}):\n").strip()
        if user_number.isdigit():
            user_number = int(user_number)
            if MIN_NUMBER <= user_number <= MAX_NUMBER:
                return user_number
        wrong_value_message()


def get_target_number() -> int:
    secure_random = random.SystemRandom()
    target_number = secure_random.randint(MIN_NUMBER, MAX_NUMBER)
    return target_number


def main():
    print("Hello! Let's play the game 'Guess the number'.")
    while True:
        attempts = 1
        target_number = get_target_number()
        while True:
            user_number = get_user_number()
            is_correct, message = check_guess(attempts, target_number, user_number)
            print(message)
            if is_correct:
                break
            attempts += 1
        play_again = ask_for_another_game()
        if play_again == "no":
            break
    print("Goodbye!")


if __name__ == "__main__":
    main()