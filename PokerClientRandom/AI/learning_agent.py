# Member 3 - Tien
'''
This class implements a learning agent which is used to save and store historical data of the opponent.
Data is stored under JSON format, and default place is set to be in the Data/opponent_stats.json file. 
This allows the agent to learn from previous games and make better decisions in future games.
'''
import os
from .opponent_model import OpponentModel
class LearningAgent:
    def __init__(self, data_file="data//opponent_stats.json"):
        """
        A learning agent that uses an opponent model to make decisions in a poker game.

        Args:
            data_file (str): Path to the JSON file for storing opponent statistics.
        
        Returns:
            None
        """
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

        Returns:
            None
        """
        self.opponent_model.record_action(player_name, action)

    def get_opponent_model(self, player_name):
        """
        Retrieve the opponent model for a specific player.

        Args:
            player_name (str): The name of the opponent.

        Returns:
            OpponentModel: The opponent model for the specified player.
        """
        return self.opponent_model

    def get_opponent_statistics(self, player_name):
        """Return statistics for a specific opponent from opponent model.

        Args:
            player_name (str): The name of the opponent.

        Returns:
            dict: A dictionary containing the opponent's statistics.
        """
        return self.opponent_model.get_statistics(player_name)

    def save_knowledge(self):
        """Save learned opponent statistics throughout multiple sessions of the game.

        Args:
            filename (str): The path to the file where statistics will be saved.

        Returns:
            None
        """
        self.opponent_model.save_to_file(self.data_file)

    def load_knowledge(self):
        """Load learned opponent statistics, used by betting strategy to make decisions based on historical data.
        This, in turn, allows the agent to retrieve data whenever new courses happen

        Args:
            filename (str): The path to the file from which statistics will be loaded.

        Returns:
            None
        """
        if os.path.exists(self.data_file):
            self.opponent_model.load_from_file(self.data_file)

    def reset_knowledge(self):
        """Reset all learned opponent statistics.
        Args:
            None
        Returns:
            None
        """
        self.opponent_model.reset_all()
