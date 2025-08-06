from art import logo
import random

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
def deal_card():
     card = random.choice(cards)
     return card

def calculate_score(card_list):
    """Take a list of cards and return the score calculated from the cards"""
    if sum(card_list) == 21 and len(card_list) == 2:
        return 0

    # 11 --> Ace: it means it can be either count as 11 or 1 depending on if the sum is over 21 or not
    if 11 in card_list and sum(card_list) > 21:
        card_list.remove(11)
        card_list.append(1)
    # As reference: 10 is considerate as a Jack or Queen or King
    return sum(card_list)

def decide_winner(p_score, d_score):
    """Decide the winner by comparing the player score p_score against the dealer score d_score."""
    if p_score == d_score:
        return "Draw 🙃"
    elif d_score == 0:
        return "Lose, opponent has Blackjack 😱"
    elif p_score == 0:
        return "Win with a Blackjack 😎"
    elif p_score > 21:
        return "You went over. You lose 😭"
    elif d_score > 21:
        return "Opponent went over. You win 😁"
    elif p_score > d_score:
        return "You win 😃"
    else:
        return "You lose 😤"

def play_black_jack():
    print(logo)
    player_cards = []
    dealer_cards = []
    dealer_score = -1
    player_score = -1

    for _ in range(2):
        player_cards.append(deal_card())
        dealer_cards.append(deal_card())

    should_continue = True
    while should_continue:
        player_score = calculate_score(player_cards)
        dealer_score = calculate_score(dealer_cards)

        print(f"Your cards: {player_cards}, current score: {player_score}")
        print(f"Computer's first card: {dealer_cards[0]}")

        # Stop when we have a blackjack or when the user has a score over 21 (A loss)
        if player_score == 0 or dealer_score == 0 or player_score > 21:
            should_continue = False
        else:
            deal_another_card = input("Type 'y' to get another card, type 'n' to pass: ").lower()
            if deal_another_card == "y":
                player_cards.append(deal_card())
            else:
                should_continue = False

    # We start to deal card for the dealer when the player has stopped dealing.
    # We will continue till the total score is over 17
    while dealer_score != 0 and dealer_score < 17:
        dealer_cards.append(deal_card())
        dealer_score = calculate_score(dealer_cards)

    print(f"Your final hand: {player_cards}, final score: {player_score}")
    print(f"Computer's final hand: {dealer_cards}, final score: {dealer_score}")
    print(decide_winner(player_score, dealer_score))

while input("Do you want to play a game of Blackjack? Type 'y' or 'n': ").lower() == "y":
    print("\n" * 20)
    play_black_jack()
