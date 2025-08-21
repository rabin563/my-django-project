import random

suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]


deck = [rank + " of " + suit for suit in suits for rank in ranks]

random.shuffle(deck)

def draw_card():
    return deck.pop()

def card_value(card):
    rank = card.split()[0]
    if rank.isdigit():
        return int(rank)
    elif rank == "Jack":
        return 11
    elif rank == "Queen":
        return 12
    elif rank == "King":
        return 13
    elif rank == "Ace":
        return 14


player1_card = draw_card()
player2_card = draw_card()

print(f"Player 1 drew: {player1_card}")
print(f"Player 2 drew: {player2_card}")

if card_value(player1_card) > card_value(player2_card):
    print("Player 1 wins!")
elif card_value(player1_card) < card_value(player2_card):
    print("Player 2 wins!")
else:
    print("It's a tie!")
