
from PokerClientRandom.AI.learning_agent import LearningAgent
import os

agent = LearningAgent()

# Simulate opponent actions
agent.observe_opponent_action("Player1", "raise")
agent.observe_opponent_action("Player1", "raise")
agent.observe_opponent_action("Player1", "call")
agent.observe_opponent_action("Player1", "fold")

# Check learned statistics
print("Before saving:")
print(agent.get_opponent_statistics("Player1"))

# Save historical data
agent.save_knowledge()

print("\nData saved!")

# Create a new agent to test loading
new_agent = LearningAgent()

print("\nAfter loading:")
print(new_agent.get_opponent_statistics("Player1"))
