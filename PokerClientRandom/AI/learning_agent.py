# Member 3 - Tien

import os

from AI.opponent_model import OpponentModel
from PokerClientRandom.AI import opponent_model

class LearningAgent:
    """
    A learning agent that uses an opponent model to make decisions in a poker game.
    """
    def __init__(self, data_file="opponent_stats.json"):
        self.opponent_model = OpponentModel()
        # Load historical opponent statistics from a file if it exists
        self.data_file = os.path.join(
            os.path.dirname(__file__),
            data_file
        )
        self.load_knowledge()

    def observe_opponent_action(self, player_name, action):
        """
        Observe an opponent's action and update the opponent model.

        Args:
            player_name (str): The name of the opponent.
            action (str): The action taken by the opponent ('fold', 'call', 'raise', 'all_in').
        """
        self.opponent_model.record_action(player_name, action)

    def get_opponent_model(self, player_name):
        """
        Retrieve the opponent model for a specific player.

        Args:
            player_name (str): The name of the opponent.
        """
        return self.opponent_model

    def get_opponent_statistics(self, player_name):
        """Return statistics for a specific opponent."""
        return self.opponent_model.get_statistics(player_name)

    def save_knowledge(self):
        """Save learned opponent statistics."""
        self.opponent_model.save_to_file(self.data_file)

    def load_knowledge(self):
        """Load learned opponent statistics."""
        if os.path.exists(self.data_file):
            self.opponent_model.load_from_file(self.data_file)

    def reset_knowledge(self):
        """Reset all learned opponent statistics."""
        self.opponent_model.reset_all()
