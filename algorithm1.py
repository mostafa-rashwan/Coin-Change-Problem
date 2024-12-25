from validation import check_input


def coin_change_naive(coins, amount):
    check_input(coins, amount)

    def solve(rem):
        if rem == 0:
            return 0             
        if rem < 0:
            return float('inf')   
        
        best = float('inf')
        for c in coins:
            res = solve(rem - c)  
            if res != float('inf'):
                best = min(best, res + 1)

        return best

    ans = solve(amount)
    return -1 if ans == float('inf') else ans


if __name__ == "__main__":
    coins = [1, 2]
    amount = 4
    print(coin_change_naive(coins, amount))  # Output: 2
