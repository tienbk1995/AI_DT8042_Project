
import unittest

from AI.hand_evaluator import evaluate_hand, compare_hands


class TestHandEvaluator(unittest.TestCase):

    # Test Ace-low straight.
    def test_ace_low_straight(self):
        hand = ['As', '2d', '3h', '4c', '5s']
        self.assertEqual(evaluate_hand(hand), (4, (5,)))

    # Test Ace-high straight.
    def test_ace_high_straight(self):
        hand = ['As', 'Kd', 'Qh', 'Jc', 'Ts']
        self.assertEqual(evaluate_hand(hand), (4, (14,)))

    # Test Ace-low straight flush.
    def test_ace_low_straight_flush(self):
        hand = ['As', '2s', '3s', '4s', '5s']
        self.assertEqual(evaluate_hand(hand), (8, (5,)))

    # Test pair comparison.
    def test_higher_pair_wins(self):
        hand1 = ['As', 'Ad', 'Kh', '9c', '2d']
        hand2 = ['Ks', 'Kd', 'Ah', '9d', '2c']

        self.assertEqual(compare_hands(hand1, hand2), 1)

    # Test kicker comparison.
    def test_higher_kicker_wins(self):
        hand1 = ['As', 'Ad', 'Kh', '9c', '2d']
        hand2 = ['Ac', 'Ah', 'Qh', '9d', '2c']

        self.assertEqual(compare_hands(hand1, hand2), 1)

    # Test two pair comparison.
    def test_two_pair_comparison(self):
        hand1 = ['As', 'Ad', 'Kh', 'Kc', '2d']
        hand2 = ['Qs', 'Qd', 'Jh', 'Jc', 'Ad']

        self.assertEqual(compare_hands(hand1, hand2), 1)

    # Test identical hand strength.
    # Suits must not break ties.
    def test_tie(self):
        hand1 = ['As', 'Kd', 'Qh', 'Jc', '9s']
        hand2 = ['Ah', 'Kc', 'Qd', 'Js', '9h']

        self.assertEqual(compare_hands(hand1, hand2), 0)

    # Test invalid number of cards.
    def test_invalid_hand_length(self):
        with self.assertRaises(ValueError):
            evaluate_hand(['As', 'Kd', 'Qh'])

    # Test duplicate cards.
    def test_duplicate_cards(self):
        with self.assertRaises(ValueError):
            evaluate_hand(['As', 'As', 'Kh', '9c', '2d'])

    
    def test_flush_beats_straight(self):
        flush = ['2h', '5h', '8h', 'Jh', 'Kh']
        straight = ['5c', '6d', '7h', '8s', '9c']

        self.assertEqual(compare_hands(flush, straight), 1)

    def test_full_house_comparison(self):
        hand1 = ['As', 'Ah', 'Ad', 'Ks', 'Kh']
        hand2 = ['Qs', 'Qh', 'Qd', 'Js', 'Jh']

        self.assertEqual(compare_hands(hand1, hand2), 1)

    def test_four_of_a_kind_kicker(self):
        hand1 = ['As', 'Ah', 'Ad', 'Ac', 'Kh']
        hand2 = ['As', 'Ah', 'Ad', 'Ac', 'Qh']

        self.assertEqual(compare_hands(hand1, hand2), 1)

    def test_three_of_a_kind_kicker(self):
        hand1 = ['As', 'Ah', 'Ad', 'Ks', 'Qh']
        hand2 = ['As', 'Ah', 'Ad', 'Js', 'Th']

        self.assertEqual(compare_hands(hand1, hand2), 1)

    def test_straight_flush_comparison(self):
        hand1 = ['5h', '6h', '7h', '8h', '9h']
        hand2 = ['6s', '7s', '8s', '9s', 'Ts']

        self.assertEqual(compare_hands(hand1, hand2), -1)

    def test_pair_kicker_comparison(self):
        hand1 = ['As', 'Ah', 'Kd', 'Qc', 'Js']
        hand2 = ['Ad', 'Ac', 'Kh', 'Qc', '9s']

        self.assertEqual(compare_hands(hand1, hand2), 1)

    def test_all_hand_categories(self):
        test_cases = [
            (['2h', '3h', '4h', '5h', '6h'], 8),
            (['As', 'Ah', 'Ad', 'Ac', 'Kh'], 7),
            (['Ks', 'Kh', 'Kd', '2c', '2d'], 6),
            (['2h', '5h', '8h', 'Jh', 'Kh'], 5),
            (['5c', '6d', '7h', '8s', '9c'], 4),
            (['As', 'Ah', 'Ad', 'Ks', 'Qh'], 3),
            (['As', 'Ah', 'Ks', 'Kh', 'Qd'], 2),
            (['As', 'Ah', 'Kd', 'Qc', 'Js'], 1),
            (['2s', '5h', '8d', 'Jc', 'Ks'], 0),
        ]

        for cards, expected_rank in test_cases:
            with self.subTest(cards=cards):
                result = evaluate_hand(cards)
                self.assertEqual(result[0], expected_rank)


if __name__ == '__main__':
    unittest.main()
