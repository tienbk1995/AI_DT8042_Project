from PokerClientRandom.AI import betting_strategy
from PokerClientRandom.AI.opponent_model import OpponentModel

model = OpponentModel()

game_state_open_check = {
    # Opening decisions
    "minimum_pot_after_open": 100,
    "current_bet": 1000,
    "remaining_chips": 200,
}

game_state_call_raise = {
    # Call/Raise decisions
    "maximum_bet": 1500,
    "minimum_raise_to": 2000,
    "current_bet": 1000,
    "remaining_chips": 200,
}

hand_strength = 0.7

print(f'action taken: {betting_strategy.decide_open_check_action(game_state_open_check, hand_strength, model,"Player2")}')
print(f'action taken: {betting_strategy.decide_call_raise_action(game_state_call_raise, hand_strength, model,"Player2")}')