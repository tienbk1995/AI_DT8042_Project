from PokerClientRandom.AI.opponent_model import OpponentModel

model = OpponentModel()

# Opening decisions
for _ in range(7):
    model.record_action("Player2", "open")

for _ in range(3):
    model.record_action("Player2", "check")

# Facing-bet decisions
for _ in range(8):
    model.record_action("Player2", "raise")

for _ in range(7):
    model.record_action("Player2", "call")

for _ in range(5):
    model.record_action("Player2", "fold")

print("Statistics:", model.get_statistics("Player2"))

print("Open probability:",
      model.get_open_probability("Player2"))

print("Raise probability:",
      model.get_raise_probability("Player2"))

print("Fold probability:",
      model.get_fold_probability("Player2"))

print("Aggression probability:",
      model.get_aggression_probability("Player2"))
