def evaluate_hand_state(
    hand_strength,
    draw_potential,
    card_strength,
    opponent_advantage
):
    weights = {
        "hand": 0.40,
        "draw": 0.25,
        "cards": 0.15,
        "opponent": 0.20
    }

    score = (
        weights["hand"] * hand_strength
        + weights["draw"] * draw_potential
        + weights["cards"] * card_strength
        + weights["opponent"] * opponent_advantage
    )

    return score


strategy_a = evaluate_hand_state(60, 20, 90, 40)
strategy_b = evaluate_hand_state(40, 85, 90, 60)

print("Strategy A:", strategy_a)
print("Strategy B:", strategy_b)