def check_input(coins, amount):
    """Raise ValueError unless amount is an integer >= 0 and every coin an integer > 0.

    A zero or negative coin never brings the remaining amount closer to 0,
    so the naive recursion would not end.
    """
    if not isinstance(amount, int) or amount < 0:
        raise ValueError(f"amount must be an integer of 0 or more, got {amount!r}")
    for c in coins:
        if not isinstance(c, int) or c <= 0:
            raise ValueError(f"each coin must be an integer above 0, got {c!r}")
