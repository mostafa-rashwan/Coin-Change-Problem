from validation import check_input


def coin_change_optimized(coins, amount):
    check_input(coins, amount)
    IMP = amount + 1

    mc = [IMP] * (amount + 1)
    mc[0] = 0

    for x in range(1, amount + 1):
        for c in coins:
            if x - c >= 0:
                mc[x] = min(mc[x], mc[x - c] + 1)

    return -1 if mc[amount] == IMP else mc[amount]


def coin_change_with_coins(coins, amount):
    """Return (minimum number of coins, the coins used), or (-1, []) if impossible."""
    check_input(coins, amount)
    IMP = amount + 1

    mc = [IMP] * (amount + 1)
    pick = [-1] * (amount + 1)  # pick[x] = last coin added in the best way to make x
    mc[0] = 0

    for x in range(1, amount + 1):
        for c in coins:
            if x - c >= 0 and mc[x - c] + 1 < mc[x]:
                mc[x] = mc[x - c] + 1
                pick[x] = c

    if mc[amount] == IMP:
        return -1, []

    used = []
    cur = amount
    while cur > 0:
        used.append(pick[cur])
        cur -= pick[cur]

    return mc[amount], used


if __name__ == "__main__":
    coins = [1, 2]
    amount = 4
    print(coin_change_optimized(coins, amount))  # Output: 2
    print(coin_change_with_coins([1, 5, 10, 20, 50, 100, 200], 27))  # Output: (4, [1, 1, 5, 20])
