
"""
Poker Probability Calculator
Member 1 - AI Poker Project

Uses exact combinatorial enumeration to calculate
the probability of obtaining each poker hand category
after exchanging cards.
"""

from itertools import combinations
from collections import Counter

from AI.hand_evaluator import (
    _evaluate_parsed_hand,
    parse_hand,
    parse_card,
    HAND_RANKS
)


# All possible cards in a standard 52-card deck.
RANKS = "23456789TJQKA"
SUITS = "cdhs"

FULL_DECK = [
    rank + suit
    for rank in RANKS
    for suit in SUITS
]
PARSED_FULL_DECK = [parse_card(card) for card in FULL_DECK]

def calculate_draw_probabilities(cards, keep_indices):
    """
    Calculate the probability of each final hand category.

    Parameters:
        cards: Five original cards, e.g.
               ['As', 'Ah', '7d', '9c', 'Ks']

        keep_indices: Indices of cards to retain.
                      Example: [0, 1] keeps the first two cards.

    Returns:
        Dictionary containing the number of outcomes
        and probability of each hand category.
    """

    if len(cards) != 5:
        raise ValueError("Exactly five original cards are required.")

    # Validate the original hand.
    parsed_original = parse_hand(cards)

    if not isinstance(keep_indices, (list, tuple)):
        raise ValueError("keep_indices must be a list or tuple.")

    if len(set(keep_indices)) != len(keep_indices):
        raise ValueError("Duplicate keep indices are not allowed.")

    if any(
        not isinstance(i, int) or isinstance(i, bool) or i not in range(5)
        for i in keep_indices
    ):
        raise ValueError("Keep indices must be between 0 and 4.")

    kept_cards = [parsed_original[i] for i in keep_indices]

    # Exclude every original card, including discarded cards.
    remaining_deck = [
        card
        for card in PARSED_FULL_DECK
        if card not in parsed_original
    ]
    cards_to_draw = 5 - len(kept_cards)

    total_combinations = 0

    # Initialize counts for all nine categories.
    category_counts = Counter({
        category: 0 for category in HAND_RANKS
    })

    # Enumerate every possible replacement combination.
    for replacement in combinations(
        remaining_deck, cards_to_draw
    ):

        final_hand = kept_cards + list(replacement)

        # Evaluate the resulting five-card hand.
        category_rank, _ = _evaluate_parsed_hand(final_hand)

        category = next(
            name for name, rank in HAND_RANKS.items()
            if rank == category_rank
        )

        category_counts[category] += 1
        total_combinations += 1

    # Calculate exact probabilities.
    probabilities = {
        category: category_counts[category] / total_combinations
        for category in HAND_RANKS
    }

    return {
        "total_combinations": total_combinations,
        "category_counts": dict(category_counts),
        "probabilities": probabilities
    }
