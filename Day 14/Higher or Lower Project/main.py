# Import modules
import random
from art import logo, vs
from game_data import data

# From solution
def format_data(account):
    """Takes the account data and returns the printable format."""
    account_name = account["name"]
    account_descr = account["description"]
    account_country = account["country"]
    return f"{account_name}, a {account_descr}, from {account_country}"

# Save the score when it succeeds and restart the game with the last data
# If it fails the game stops, and we display the score
def check_answer(user_guess, a_followers, b_followers):
    """
      Check if the user guess is correct and return True if it's correct.
      False if it's wrong and None if the guess is wrong.
     """
    if user_guess != "a" and user_guess != "b":
        return None

    if a_followers > b_followers:
        return user_guess == "a"
    else:
        return user_guess == "b"

def high_and_lower_game():
    second_data = random.choice(data)
    score = 0
    answer = ""
    game_should_continue = True
    while game_should_continue:
        print(logo)
        first_data = second_data
        second_data = random.choice(data)

        if first_data == second_data:
            while first_data == second_data:
                second_data = random.choice(data)

        if answer != "":
            is_right = check_answer(
                user_guess=answer,
                a_followers=first_data["follower_count"],
                b_followers=second_data["follower_count"]
            )

            if is_right:
                score += 1
                print(f"You're right! Current score: {score}.")
            elif not is_right:
                print(f"Sorry, that's wrong, Final score: {score}.")
                return

        print(f"Compare A: {format_data(first_data)}")
        print(vs)
        print(f"Against B: {format_data(second_data)}")

        answer = input("Who has more followers? Type 'A' or 'B': ").lower()
        print("\n" * 20)


high_and_lower_game()