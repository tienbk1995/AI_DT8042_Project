from PokerClientRandom.AI import betting_strategy
from PokerClientRandom.AI.opponent_model import OpponentModel

model = OpponentModel()

game_state = {
    # Opening decisions
    "minimum_pot_after_open": 100,
    "current_bet": 1000,
    "remaining_chips": 200,
}

hand_strength = 0.7

print(f'action taken: {betting_strategy.decide_open_check_action(game_state, hand_strength, model,"Player2")}')