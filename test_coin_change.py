import unittest
from itertools import combinations_with_replacement, product

from algorithm1 import coin_change_naive
from algorithm2 import coin_change_optimized, coin_change_with_coins


def brute_force(coins, amount):
    """Try every group of 0, 1, 2, ... coins; the first group with the right sum is the smallest."""
    if amount == 0:
        return 0
    for size in range(1, amount + 1):
        for group in combinations_with_replacement(coins, size):
            if sum(group) == amount:
                return size
    return -1


class CoinChangeTest(unittest.TestCase):
    def assert_minimum(self, coins, amount, expected):
        self.assertEqual(coin_change_naive(coins, amount), expected)
        self.assertEqual(coin_change_optimized(coins, amount), expected)
        count, used = coin_change_with_coins(coins, amount)
        self.assertEqual(count, expected)
        if expected == -1:
            self.assertEqual(used, [])
        else:
            self.assertEqual(len(used), expected)
            self.assertEqual(sum(used), amount)
            self.assertLessEqual(set(used), set(coins))

    def test_report_examples(self):
        self.assert_minimum([1, 3, 4], 6, 2)
        self.assert_minimum([2, 4], 7, -1)
        self.assert_minimum([5, 10], 0, 0)

    def test_no_coins(self):
        self.assert_minimum([], 0, 0)
        self.assert_minimum([], 5, -1)

    def test_repeated_and_unsorted_coins(self):
        self.assert_minimum([4, 1, 4, 3], 6, 2)

    def test_coin_larger_than_amount(self):
        self.assert_minimum([5], 3, -1)

    def test_matches_brute_force(self):
        for coins in product(range(1, 7), repeat=3):
            for amount in range(11):
                with self.subTest(coins=coins, amount=amount):
                    self.assert_minimum(coins, amount, brute_force(coins, amount))

    def test_large_amount(self):
        # Too large for the naive version. 99,999 is odd, so one coin of 1 is needed.
        self.assertEqual(coin_change_optimized([1, 2], 99_999), 50_000)
        count, used = coin_change_with_coins([1, 2], 99_999)
        self.assertEqual((count, sum(used)), (50_000, 99_999))

    def test_invalid_input_is_rejected(self):
        solvers = (coin_change_naive, coin_change_optimized, coin_change_with_coins)
        cases = (([1, 2], -1), ([1, 2], 2.5), ([0, 2], 4), ([-1, 2], 4), ([0.5], 1))
        for solve, (coins, amount) in product(solvers, cases):
            with self.subTest(solver=solve.__name__, coins=coins, amount=amount):
                with self.assertRaises(ValueError):
                    solve(coins, amount)


if __name__ == "__main__":
    unittest.main()
