import random

SUITS = ["Kreuz", "Pik", "Herz", "Karo"]
RANKS = ["7", "8", "9", "10", "Bube", "Dame", "König", "Ass"]


def main():
    random.seed()
    deck = create_deck()
    card = random.choice(deck)
    print(card)
    deck.remove(card)
    print(deck)
    print(len(deck))


def create_deck():
    deck = []
    for suit in SUITS:
        for rank in RANKS:
            deck.append(f"{suit} {rank}")
    return deck


main()
