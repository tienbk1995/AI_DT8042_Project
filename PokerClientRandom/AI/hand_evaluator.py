
"""
Hand Evaluator
Member 1 - AI Poker Project
"""

# Convert card ranks into standard poker values.
RANK_VALUES = {
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "T": 10,
    "J": 11,
    "Q": 12,
    "K": 13,
    "A": 14
}

# Valid card suits.
VALID_SUITS = {"c", "d", "h", "s"}


def parse_card(card):
    """
    Convert a card string into numerical rank and suit.

    Example:
        'Ad' -> (14, 'd')
        '5h' -> (5, 'h')
    """

    if not isinstance(card, str) or len(card) != 2:
        raise ValueError(f"Invalid card format: {card}")

    rank_symbol = card[0].upper()
    suit = card[1].lower()

    if rank_symbol not in RANK_VALUES:
        raise ValueError(f"Invalid card rank: {rank_symbol}")

    if suit not in VALID_SUITS:
        raise ValueError(f"Invalid card suit: {suit}")

    return RANK_VALUES[rank_symbol], suit


def parse_hand(cards):
    """
    Convert five card strings into numerical representations.
    """

    if len(cards) != 5:
        raise ValueError("A poker hand must contain exactly five cards.")

    parsed_cards = [parse_card(card) for card in cards]

    if len(set(parsed_cards)) != 5:
        raise ValueError("Duplicate cards are not allowed.")

    return parsed_cards




from collections import Counter

# Higher number means a stronger hand.
HAND_RANKS = {
    "high_card": 0,
    "one_pair": 1,
    "two_pair": 2,
    "three_of_a_kind": 3,
    "straight": 4,
    "flush": 5,
    "full_house": 6,
    "four_of_a_kind": 7,
    "straight_flush": 8
}

# def _evaluate_parsed_hand(parsed):
#     """
#     Evaluate five already-parsed cards.

#     Each card is represented as (rank, suit).
#     This function skips parsing and validation.
#     """

#     ranks = [card[0] for card in parsed]
#     suits = [card[1] for card in parsed]

#     counts = Counter(ranks)

#     # Rank groups: first by frequency, then by card value.
#     groups = sorted(
#         counts.items(),
#         key=lambda item: (item[1], item[0]),
#         reverse=True
#     )

#     is_flush = len(set(suits)) == 1

#     unique_ranks = sorted(set(ranks))

#     # Check normal straights.
#     is_straight = (
#         len(unique_ranks) == 5
#         and unique_ranks[-1] - unique_ranks[0] == 4
#     )

#     straight_high = unique_ranks[-1] if is_straight else 0

#     # Special case: Ace-low straight (A-2-3-4-5).
#     if unique_ranks == [2, 3, 4, 5, 14]:
#         is_straight = True
#         straight_high = 5

#     # 1. Straight Flush
#     if is_straight and is_flush:
#         return (8, (straight_high,))

#     # 2. Four of a Kind
#     if groups[0][1] == 4:
#         return (7, (groups[0][0], groups[1][0]))

#     # 3. Full House
#     if groups[0][1] == 3 and groups[1][1] == 2:
#         return (6, (groups[0][0], groups[1][0]))

#     # 4. Flush
#     if is_flush:
#         return (5, tuple(sorted(ranks, reverse=True)))

#     # 5. Straight
#     if is_straight:
#         return (4, (straight_high,))

#     # 6. Three of a Kind
#     if groups[0][1] == 3:
#         kickers = sorted(
#             [rank for rank in ranks if rank != groups[0][0]],
#             reverse=True
#         )
#         return (3, (groups[0][0], *kickers))

#     # 7. Two Pair
#     if groups[0][1] == 2 and groups[1][1] == 2:
#         pairs = sorted(
#             [rank for rank, count in groups if count == 2],
#             reverse=True
#         )
#         kicker = next(
#             rank for rank, count in groups if count == 1
#         )
#         return (2, (*pairs, kicker))

#     # 8. One Pair
#     if groups[0][1] == 2:
#         pair_rank = groups[0][0]
#         kickers = sorted(
#             [rank for rank in ranks if rank != pair_rank],
#             reverse=True
#         )
#         return (1, (pair_rank, *kickers))

#     # 9. High Card
#     return (0, tuple(sorted(ranks, reverse=True)))



def _evaluate_parsed_hand(parsed):
    """
    Fast evaluation of five already-parsed, unique cards.
    Each card is represented as (rank, suit).
    """

    ranks = [card[0] for card in parsed]
    suits = [card[1] for card in parsed]

    # Count occurrences of each rank (2 through 14).
    rank_counts = [0] * 15

    for rank in ranks:
        rank_counts[rank] += 1

    # Collect ranks by frequency, in descending rank order.
    four_rank = 0
    three_rank = 0
    pairs = []
    singles = []

    for rank in range(14, 1, -1):
        count = rank_counts[rank]

        if count == 4:
            four_rank = rank
        elif count == 3:
            three_rank = rank
        elif count == 2:
            pairs.append(rank)
        elif count == 1:
            singles.append(rank)

    is_flush = all(suit == suits[0] for suit in suits)

    # Check whether all five ranks are consecutive.
    unique_ranks = [
        rank for rank in range(2, 15)
        if rank_counts[rank] > 0
    ]

    is_straight = (
        len(unique_ranks) == 5
        and unique_ranks[-1] - unique_ranks[0] == 4
    )

    straight_high = unique_ranks[-1] if is_straight else 0

    # Ace-low straight: A-2-3-4-5.
    if unique_ranks == [2, 3, 4, 5, 14]:
        is_straight = True
        straight_high = 5

    sorted_ranks = tuple(sorted(ranks, reverse=True))

    # 1. Straight Flush
    if is_straight and is_flush:
        return (8, (straight_high,))

    # 2. Four of a Kind
    if four_rank:
        return (7, (four_rank, singles[0]))

    # 3. Full House
    if three_rank and pairs:
        return (6, (three_rank, pairs[0]))

    # 4. Flush
    if is_flush:
        return (5, sorted_ranks)

    # 5. Straight
    if is_straight:
        return (4, (straight_high,))

    # 6. Three of a Kind
    if three_rank:
        return (3, (three_rank, *singles))

    # 7. Two Pair
    if len(pairs) == 2:
        return (2, (*pairs, singles[0]))

    # 8. One Pair
    if len(pairs) == 1:
        return (1, (pairs[0], *singles))

    # 9. High Card
    return (0, sorted_ranks)



def evaluate_hand(cards):
    """
    Evaluate a five-card poker hand.

    Input:
        ['As', 'Ad', 'Kh', '9c', '2d']

    Output:
        (category_rank, tie_breakers)
    """

    parsed = parse_hand(cards)

    return _evaluate_parsed_hand(parsed)


def compare_hands(hand1, hand2):
    """
    Compare two five-card hands.

    Returns:
        1  = hand1 wins
        0  = tie
       -1  = hand2 wins
    """

    score1 = evaluate_hand(hand1)
    score2 = evaluate_hand(hand2)

    if score1 > score2:
        return 1
    elif score1 < score2:
        return -1
    else:
        return 0
