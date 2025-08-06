import random
from art import logo

ATTEMPTS_PER_DIFFICULTY = {
    "easy": 10,
    "hard": 5,
}

def decrease_attempt(attempt):
    return attempt - 1

def set_attempt():
    difficulty = input("Choose a difficulty: 'easy' or 'hard': ").lower()
    if difficulty in ATTEMPTS_PER_DIFFICULTY:
        return ATTEMPTS_PER_DIFFICULTY[difficulty]
    else:
        return 0

def check_guess(user_guess, answer, attempt):
    """ Check answer against guess, return the number of attempts remaining """
    if user_guess < answer:
        print("Too low.")
        return decrease_attempt(attempt)
    elif user_guess > answer:
        print("Too high.")
        return decrease_attempt(attempt)
    else:
        print(f"Congratulations !!! You got it! The answer was {answer}.")

print(logo)
print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100")
number_to_guess = random.randint(1, 100)

def guess_number():
    attempts = set_attempt()
    guess = 0
    while not number_to_guess == guess and attempts != 0:
        print(f"You have {attempts} attempts remaining to guess the number.")
        guess = int(input("Make a guess: "))
        attempts = check_guess(guess, number_to_guess, attempts)

        if attempts == 0:
            print(f"You run out of guesses, you loose. The answer was: {number_to_guess}.")
        elif guess != number_to_guess:
            print("Guess again.")

guess_number()