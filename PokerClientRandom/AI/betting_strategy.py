# Member 3 - Tien
'''
This class models betting strategies in a poker game.
Input: Game state, Hand strength, and opponent statistics.
Output: Betting decision ['fold', 'check', 'call', 'raise', 'all_in', 'draw', 'open'] based on the current game state and opponent behavior.
'''
import ClientBase


def decide_call_raise_action(game_state, hand_strength, opponent_model, opponent_name):
    """
    Decide whether to fold, call, or raise.

    Args:
        game_state (dict):
            maximum_bet
            minimum_raise_to
            current_bet
            remaining_chips

        hand_strength (float):
            Normalized hand strength between 0.0 and 1.0.

        opponent_model (OpponentModel):
            Shared opponent model instance.

        opponent_name (str):
            Name of the opponent being evaluated.

    Returns:
        String action, or (action, amount) for a raise.
    """
    # 1. Extract game information
    maximum_bet = game_state["maximum_bet"]
    minimum_raise_to = game_state["minimum_raise_to"]
    current_bet = game_state["current_bet"]
    remaining_chips = game_state["remaining_chips"]

    total_chips = current_bet + remaining_chips

    # 2. Retrieve opponent statistics
    opponent_stats = opponent_model.get_statistics(opponent_name)
    raise_rate = opponent_stats.get("raise_rate", 0.0)
    call_rate = opponent_stats.get("call_rate", 0.0)

    # 3. Estimate opponent aggression
    opponent_aggressive = raise_rate > 0.30

    # 4. Set decision thresholds
    if opponent_aggressive:
        call_threshold = 0.65
        raise_threshold = 0.85
    else:
        call_threshold = 0.45
        raise_threshold = 0.70

    # 5. Check whether calling is affordable
    can_call = total_chips >= maximum_bet

    # 6. Check whether raising is affordable
    can_raise = total_chips >= minimum_raise_to

    # Strong hand: raise if possible
    if hand_strength >= raise_threshold and can_raise:

        # Raise to the minimum legal amount
        raise_amount = minimum_raise_to

        return (
            ClientBase.BettingAnswer.ACTION_RAISE,
            raise_amount
        )

    # Medium/strong hand: call if possible
    if hand_strength >= call_threshold and can_call:

        return ClientBase.BettingAnswer.ACTION_CALL

    # Weak hand or insufficient chips
    return ClientBase.BettingAnswer.ACTION_FOLD
