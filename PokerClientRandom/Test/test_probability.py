
import unittest

from AI.probability import calculate_draw_probabilities


class TestProbability(unittest.TestCase):

    def test_keep_two_aces(self):
        cards = ['As', 'Ah', '7d', '9c', 'Ks']

        result = calculate_draw_probabilities(
            cards,
            keep_indices=[0, 1]
        )

        # Drawing three cards from 47 remaining cards.
        self.assertEqual(
            result["total_combinations"],
            16215
        )

        self.assertAlmostEqual(
            sum(result["probabilities"].values()),
            1.0
        )

        self.assertEqual(
            sum(result["category_counts"].values()),
            result["total_combinations"]
        )

    def test_keep_all_cards(self):
        cards = ['As', 'Ah', '7d', '9c', 'Ks']

        result = calculate_draw_probabilities(
            cards,
            keep_indices=[0, 1, 2, 3, 4]
        )

        self.assertEqual(result["total_combinations"], 1)

        self.assertEqual(
            result["category_counts"]["one_pair"],
            1
        )

    def test_invalid_indices(self):
        cards = ['As', 'Ah', '7d', '9c', 'Ks']

        with self.assertRaises(ValueError):
            calculate_draw_probabilities(cards, [0, 1, 5])

    def test_duplicate_indices(self):
        cards = ['As', 'Ah', '7d', '9c', 'Ks']

        with self.assertRaises(ValueError):
            calculate_draw_probabilities(cards, [0, 0])


if __name__ == "__main__":
    unittest.main()
