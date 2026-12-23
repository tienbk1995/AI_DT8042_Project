# Member 3 - Tien
'''
This class models the behavior of opponents in a poker game.
Input: Player name and action taken by the player.
Output: Statistics of the player's actions, including the frequency of each action taken.
'''
class OpponentModel:

    def __init__(self):
        self.opponents = {}
        self.actionlist = ["open", "raise", "call", "check", "fold", "all_in", "draw"]

    def _initialize_player(self, player_name):
        """Create statistics for a new opponent."""
        if player_name not in self.opponents:
            self.opponents[player_name] = {
                "open": 0,
                "raise": 0,
                "call": 0,
                "check": 0,
                "fold": 0,
                "all_in": 0,
                "draw": 0,
                "total_actions": 0
            }

    def record_action(self, player_name, action):
        """Record an opponent's action."""
        self._initialize_player(player_name)
        if action not in self.opponents[player_name]:
            print(f"Warning: Action '{action}' is not recognized for player '{player_name}'.")
            return
        if action in self.opponents[player_name]:
            self.opponents[player_name][action] += 1
            self.opponents[player_name]["total_actions"] += 1

    def get_statistics(self, player_name):
        """Get the statistics for a specific opponent."""
        self._initialize_player(player_name)
        stats = self.opponents[player_name].copy()
        total = stats["total_actions"]
        if total > 0:
            for action in self.actionlist:
                stats[action + '_rate'] = stats[action] / total
        return stats
    
    # Bayesian probability calculation for opponent behavior
    def _bayesian_probability(
        self,
        positive_count,
        negative_count,
        alpha=1,
        beta=1
    ):
        """Calculate the Beta-Binomial posterior mean."""

        return (
            alpha + positive_count
        ) / (
            alpha + beta + positive_count + negative_count
        )


    def get_open_probability(
        self,
        player_name,
    ):
        stats = self.get_statistics(player_name)

        return self._bayesian_probability(
            stats["open_rate"],
            stats["check_rate"]
        )

    def get_aggression_probability(
        self,
        player_name,
    ):
        stats = self.get_statistics(player_name)

        return self._bayesian_probability(
            stats["raise_rate"],
            stats["call_rate"]
        )

    def get_fold_probability(
        self,
        player_name,
    ):
        stats = self.get_statistics(player_name)

        return self._bayesian_probability(
            stats["fold_rate"],
            stats["call_rate"]
        )

    def get_all_statistics(self):
        return {
            player: self.get_statistics(player)
            for player in self.opponents
        }
