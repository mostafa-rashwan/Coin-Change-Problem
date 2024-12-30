# Coin Change: naive recursion and dynamic programming

Given coin values and a target amount, find the smallest number of coins that adds up to exactly that amount. Each coin can be used any number of times. If the amount cannot be made, the answer is `-1`.

This is an algorithm study in Python. It solves the problem in two ways and measures how much work each one does.

| Coins | Amount | Answer | Why |
| --- | --- | --- | --- |
| 1, 3, 4 | 6 | 2 | 3 + 3 |
| 2, 4 | 7 | -1 | even coins cannot make an odd amount |
| 5, 10 | 0 | 0 | nothing to pay |

## Run it

It needs Python 3 and no other packages. It was tested with Python 3.12.

```
python algorithm1.py       # example with the naive version
python algorithm2.py       # example with dynamic programming
python compare.py          # measure both
python -m unittest         # run the tests
```

To use it from Python:

```python
from algorithm2 import coin_change_optimized, coin_change_with_coins

coin_change_optimized([1, 3, 4], 6)    # 2
coin_change_with_coins([1, 3, 4], 6)   # (2, [3, 3])
```

## How the two versions work

**Naive recursion** (`algorithm1.py`). To make an amount, try each coin as the next one, solve what remains, and keep the best result. The same remaining amounts are solved again and again.

**Dynamic programming** (`algorithm2.py`). Build a table `mc`, where `mc[x]` is the fewest coins that make `x`. Start from `mc[0] = 0` and fill it upwards:

```
mc[x] = min(mc[x - c] + 1)   for every coin c that is not larger than x
```

Each amount is solved once. `coin_change_with_coins` also remembers the last coin chosen for each amount, then walks back from the target to list the coins.

## Complexity

`A` is the amount, `k` the number of coins and `c_min` the smallest coin.

| | Time | Extra space |
| --- | --- | --- |
| Naive recursion | exponential in `A`, at most O(k^⌈A / c_min⌉) for k ≥ 2 | O(A / c_min), the recursion depth |
| Dynamic programming | Θ(A · k) | Θ(A) |

The naive bound is an upper limit, not the exact growth, because larger coins end their branches sooner. For coins 1, 3 and 4 the bound grows 3 times for each unit added to the amount, while the measured calls grow about 1.62 times.

Output of `compare.py`, without the time columns, which depend on the machine:

| Coins | Amount | Naive calls | DP steps |
| --- | ---: | ---: | ---: |
| 1, 3, 4 | 6 | 46 | 18 |
| 2, 4 | 7 | 15 | 14 |
| 1, 3, 4 | 10 | 313 | 30 |
| 1, 3, 4 | 20 | 38,446 | 60 |
| 1, 3, 4 | 25 | 426,388 | 75 |
| 1, 2 | 1,000,000 | not run | 2,000,000 |

Naive calls are counted while the function runs. DP steps are `A × k`, the number of times its inner loop runs.

## Limits

- Coins must be integers above 0 and the amount an integer of 0 or more. Anything else raises `ValueError`. For money with decimals, use the smallest unit, such as piastres or cents.
- The naive version is only practical for small amounts. When `A / c_min` is close to 1,000 it also reaches Python's default recursion limit.
- The dynamic programming table has one entry for every amount up to `A`, so its memory grows with the amount itself.

## Tests

The tests compare all three functions with a separate brute-force search, for every ordered choice of three coins from 1 to 6 and every amount from 0 to 10. They also cover the report's examples, no coins, repeated coins, a large amount and rejected input.

## Report

[Coin_Change_Algorithms_Report.pdf](Coin_Change_Algorithms_Report.pdf) has the problem definition, pseudocode, a recursion tree, the complexity analysis and the measurements. Its source is [report.html](report.html); to rebuild the PDF, open that file in Chrome and print it to PDF with background graphics on.
