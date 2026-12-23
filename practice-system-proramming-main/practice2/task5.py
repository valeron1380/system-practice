def coinChange(coins, amount):
    min_coins = [None] * (amount + 1)
    min_coins[0] = 0

    for current_sum in range(1, amount + 1):
        for coin in coins:
            if current_sum >= coin and min_coins[current_sum - coin] is not None:
                new_count = min_coins[current_sum - coin] + 1
                
                if min_coins[current_sum] is None or new_count < min_coins[current_sum]:
                    min_coins[current_sum] = new_count

    if min_coins[amount] is None:
        return -1
    return min_coins[amount]

print(coinChange([1, 2, 5], 11))
print(coinChange([2], 3))
print(coinChange([1, 2, 5, 10], 0))