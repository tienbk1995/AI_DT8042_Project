
import json


class OpponentModel:
    """
    Tracks opponent behaviour and estimates action tendencies
    using Bayesian Beta-Binomial estimation.
    """

    ACTIONS = [
        "open",
        "check",
        "raise",
        "call",
        "fold",
        "all_in",
        "draw"
    ]

    def __init__(self, alpha=1, beta=1):
        self.opponents = {}

        # Beta prior parameters
        self.alpha = alpha
        self.beta = beta

    # --------------------------------------------------
    # 1. Initialize opponent
    # --------------------------------------------------

    def _initialize_player(self, player_name):
        if player_name not in self.opponents:

            self.opponents[player_name] = {
                # Observed actions
                action: 0 for action in self.ACTIONS
            }

            # Decision opportunities
            self.opponents[player_name].update({
                "open_opportunities": 0,
                "facing_bet_opportunities": 0
            })

    # --------------------------------------------------
    # 2. Record opponent action
    # --------------------------------------------------

    def record_action(self, player_name, action):
        """
        Record an opponent's observed action.

        Open / Check:
            Counts as an opening opportunity.

        Raise / Call / Fold / All-in:
            Counts as a facing-bet opportunity.
        """

        if action not in self.ACTIONS:
            raise ValueError(f"Unknown action: {action}")

        self._initialize_player(player_name)

        stats = self.opponents[player_name]

        # Record action
        stats[action] += 1

        # Record corresponding completed opportunity
        if action in ("open", "check"):
            stats["open_opportunities"] += 1

        elif action in ("raise", "call", "fold", "all_in"):
            stats["facing_bet_opportunities"] += 1

    # --------------------------------------------------
    # 3. Retrieve raw statistics
    # --------------------------------------------------

    def get_statistics(self, player_name):
        self._initialize_player(player_name)

        return self.opponents[player_name].copy()

    def get_all_statistics(self):
        return {
            player: self.get_statistics(player)
            for player in self.opponents
        }

    # --------------------------------------------------
    # 4. Bayesian probability calculation
    # --------------------------------------------------

    def _bayesian_probability(
        self,
        positive_count,
        negative_count
    ):
        """
        Calculate posterior mean using Beta-Binomial model.
        """

        return (
            self.alpha + positive_count
        ) / (
            self.alpha
            + self.beta
            + positive_count
            + negative_count
        )

    # --------------------------------------------------
    # 5. Estimate opening tendency
    # --------------------------------------------------

    def get_open_probability(self, player_name):
        stats = self.get_statistics(player_name)

        opens = stats["open"]
        checks = stats["check"]

        return self._bayesian_probability(
            opens,
            checks
        )

    # --------------------------------------------------
    # 6. Estimate raising tendency
    # --------------------------------------------------

    def get_raise_probability(self, player_name):
        stats = self.get_statistics(player_name)

        raises = stats["raise"]
        non_raises = (
            stats["call"]
            + stats["fold"]
            + stats["all_in"]
        )

        return self._bayesian_probability(
            raises,
            non_raises
        )

    # --------------------------------------------------
    # 7. Estimate folding tendency
    # --------------------------------------------------

    def get_fold_probability(self, player_name):
        stats = self.get_statistics(player_name)

        folds = stats["fold"]
        non_folds = (
            stats["raise"]
            + stats["call"]
            + stats["all_in"]
        )

        return self._bayesian_probability(
            folds,
            non_folds
        )

    # --------------------------------------------------
    # 8. Estimate aggression
    # --------------------------------------------------

    def get_aggression_probability(self, player_name):
        """
        Estimate raising tendency when facing a bet.

        All-in is treated as an aggressive action.
        """

        stats = self.get_statistics(player_name)

        aggressive_actions = (
            stats["raise"]
            + stats["all_in"]
        )

        non_aggressive_actions = (
            stats["call"]
            + stats["fold"]
        )

        return self._bayesian_probability(
            aggressive_actions,
            non_aggressive_actions
        )

    # --------------------------------------------------
    # 9. Reset opponent statistics
    # --------------------------------------------------

    def reset_player(self, player_name):
        if player_name in self.opponents:
            del self.opponents[player_name]

    def reset_all(self):
        self.opponents.clear()

    # --------------------------------------------------
    # 10. Save/load opponent statistics to/from file
    # --------------------------------------------------
    def save_to_file(self, filename):
        """Save opponent statistics to a JSON file."""
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(self.opponents, file, indent=4)

    def load_from_file(self, filename):
        """Load opponent statistics from a JSON file."""
        try:
            with open(filename, "r", encoding="utf-8") as file:
                self.opponents = json.load(file)
        except FileNotFoundError:
            print(f"File {filename} not found.")
        except json.JSONDecodeError:
            print(f"Error decoding JSON from {filename}.")
