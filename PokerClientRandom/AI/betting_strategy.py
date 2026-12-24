# Member 3 - Tien
'''
This class models betting strategies in a poker game.
Input: Game state, Hand strength, and opponent statistics.
Output: Betting decision ['fold', 'check', 'call', 'raise', 'all_in', 'draw', 'open'] 
        based on the current game state and opponent behavior.
'''
import random
import ClientBase
from . import opponent_model

# Strategy configuration paramenters
# Default thresholds will be changed later based on observed opponents data
# 1. Opening thresholds
OPENING_AGGRESSIVE = {
    "open": 0.65,
}

OPENING_PASSIVE = {
    "open": 0.45,
}

# 2. Facing bet thresholds
AGGRESSIVE_OPPONENT = {
    "call_threshold": 0.60,
    "raise_threshold": 0.80,
    "all_in": 0.95
}

PASSIVE_OPPONENT = {
    "call_threshold": 0.45,
    "raise_threshold": 0.70,
    "all_in": 0.95
}

# Decision-making function
def decide_call_raise_action(game_state={}, hand_strength=0.0, opponent_model=None, opponent_names=None):
    """
    Decide whether to fold, call, or raise.
    Called by the poker client when facing a bet.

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

        opponent_names (list of str):
            Names of the opponents being evaluated.

    Returns:
        String action taken (call, all-in, fold), or (action, amount) for a raise.
    """
    # 1. Extract game state information
    maximum_bet = game_state["maximum_bet"]
    minimum_raise_to = game_state["minimum_raise_to"]
    current_bet = game_state["current_bet"]
    remaining_chips = game_state["remaining_chips"]

    # 1.1 Calculate total chips available for betting
    total_chips = current_bet + remaining_chips

    # 2. Estimate overall opponent aggression
    if opponent_names:
        aggression_probabilities = [
            opponent_model.get_aggression_probability(name)
            for name in opponent_names
        ]
        # Calculate average aggression probability across all opponents
        aggression_probability = (
            sum(aggression_probabilities)
            / len(aggression_probabilities)
        )
    else:
        # Neutral prior when no opponent history is available
        aggression_probability = 0.5

    # 3. Determine opponent aggression, threshold set at 0.60 for aggressive behavior
    opponent_aggressive = aggression_probability >= 0.60

    # 4. Set decision thresholds
    if opponent_aggressive:
        call_threshold = AGGRESSIVE_OPPONENT["call_threshold"]
        raise_threshold = AGGRESSIVE_OPPONENT["raise_threshold"]
        all_in_threshold = AGGRESSIVE_OPPONENT["all_in"]
    else:
        call_threshold = PASSIVE_OPPONENT["call_threshold"]
        raise_threshold = PASSIVE_OPPONENT["raise_threshold"]
        all_in_threshold = PASSIVE_OPPONENT["all_in"]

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

    # Cannot afford to call, but hand is strong enough to go all-in
    if hand_strength >= all_in_threshold and not can_call:

        return ClientBase.BettingAnswer.ACTION_ALL_IN

    # Weak hand or insufficient chips
    return ClientBase.BettingAnswer.ACTION_FOLD



def decide_open_check_action(game_state={}, hand_strength=0.0, opponent_model=None, opponent_names=None):
    '''
    Decide whether to open or check.
    Called by the poker client when facing an opportunity to open or check after the ante (initial forced bet).

    Args:
        game_state (dict):
            minimum_pot_after_open
            current_bet
            remaining_chips
        hand_strength (float): The strength of the player's hand.
        opponent_model (OpponentModel): The model used to analyze opponent behavior.
        opponent_names (list): A list of opponent names.
    
    Returns:
        A tuple containing the action ('open' or 'check') and the amount to open if applicable.
    '''
    # 1. Extract game information
    minimum_pot_after_open = game_state["minimum_pot_after_open"]
    current_bet = game_state["current_bet"]
    remaining_chips = game_state["remaining_chips"]

    # 1.1 Calculate total chips available for betting
    total_chips = current_bet + remaining_chips

    # 2. Estimate overall opponent aggression
    if opponent_names:
        open_probabilities = [
            opponent_model.get_open_probability(name)
            for name in opponent_names
        ]
        # Calculate average open probability across all opponents
        open_probabilities = (
            sum(open_probabilities)
            / len(open_probabilities)
        )
    else:
        # Neutral prior when no opponent history is available
        open_probabilities = 0.5

    # 3. Determine opponent aggression
    opponent_open_frequency = open_probabilities >= 0.60

    # 4. Set decision thresholds
    if opponent_open_frequency:
        open_threshold = OPENING_AGGRESSIVE["open"]
    else:
        open_threshold = OPENING_PASSIVE["open"]

    # 5. Check whether opening is affordable
    can_open = total_chips >= minimum_pot_after_open

    # 6. Check the possible amount to open, choose randomly 
    # between minimum and minimum + 10, but ensure it does not exceed total chips
    minimum_to_open = minimum_pot_after_open + random.randint(0, 10)  \
                        if total_chips + 10 >= minimum_pot_after_open \
                        else minimum_pot_after_open

    # Strong hand: open if possible
    if hand_strength >= open_threshold and can_open:

        # Open to the minimum legal amount
        open_amount = minimum_to_open

        return (
            ClientBase.BettingAnswer.ACTION_OPEN,
            open_amount
        )

    # Medium/weak hand: check to pass
    return ClientBase.BettingAnswer.ACTION_CHECK
