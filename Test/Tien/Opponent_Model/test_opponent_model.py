from PokerClientRandom.AI.opponent_model import OpponentModel

model = OpponentModel()

# Simulate opponent behaviour
for _ in range(8):
    model.record_action("Player2", "raise")

for _ in range(2):
    model.record_action("Player2", "call")

# Retrieve estimates
print("Statistics:", model.get_statistics("Player2"))

print(
    "Aggression probability:",
    model.get_aggression_probability("Player2")
)
