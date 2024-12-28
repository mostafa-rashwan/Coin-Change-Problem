"""Compare how much work the two algorithms do for the same input."""
import sys
import time

from algorithm1 import coin_change_naive
from algorithm2 import coin_change_optimized


def count_naive_calls(coins, amount):
    """Run the naive version and count the calls to its inner solve()."""
    calls = 0

    def on_event(frame, event, arg):
        nonlocal calls
        if event == "call" and frame.f_code.co_name == "solve":
            calls += 1

    sys.setprofile(on_event)  # Python calls on_event at every function call
    try:
        coin_change_naive(coins, amount)
    finally:
        sys.setprofile(None)
    return calls


def seconds(solve, coins, amount):
    start = time.perf_counter()
    solve(coins, amount)
    return time.perf_counter() - start


if __name__ == "__main__":
    print(f"{'coins':<12}{'amount':>9}{'naive calls':>13}{'DP steps':>11}{'naive s':>10}{'DP s':>10}")
    for coins, amount in [([1, 3, 4], 6), ([2, 4], 7), ([1, 3, 4], 10), ([1, 3, 4], 20), ([1, 3, 4], 25)]:
        calls = count_naive_calls(coins, amount)
        steps = amount * len(coins)  # the DP loops always run amount x len(coins) times
        naive_s = seconds(coin_change_naive, coins, amount)
        dp_s = seconds(coin_change_optimized, coins, amount)
        print(f"{str(coins):<12}{amount:>9,}{calls:>13,}{steps:>11,}{naive_s:>10.4f}{dp_s:>10.4f}")

    # The naive version could not finish this one.
    coins, amount = [1, 2], 1_000_000
    dp_s = seconds(coin_change_optimized, coins, amount)
    print(f"{str(coins):<12}{amount:>9,}{'-':>13}{amount * len(coins):>11,}{'-':>10}{dp_s:>10.4f}")
