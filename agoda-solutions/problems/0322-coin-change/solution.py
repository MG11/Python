class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [amount + 1 for _ in range(amount+1)]
        dp[0] = 0
        for i in range(len(coins)):
            for j in range(1, amount+1):
                if (coins[i] <= j):
                    dp[j] = min(dp[j], dp[j-coins[i]] + 1)
        return dp[-1] if dp[-1] != amount + 1 else -1

"""
## Problem

Find the minimum number of coins needed to make `amount`.

## Algorithm

Use bottom-up dynamic programming. `dp[j]` is the minimum coins needed for
amount `j`, initialized above the maximum possible result.

For each coin and each amount:

- Skip the amount if the coin is too large.
- Otherwise, use `1 + dp[j - coin]`.

This implementation uses unbounded coin choices: the same coin may be used
again.

## Complexity

- Time: `O(coins * amount)`
- Space: `O(amount)`

## Dry Run: `coins = [1, 2, 5]`, `amount = 11`

| Amount | Candidates | Minimum coins |
|---:|---|---:|
| `0` | Base case | `0` |
| `5` | `1` coin from `0` or smaller combinations | `1` |
| `6` | `1 + dp[5]` or `1 + dp[4]` | `2` |
| `10` | `1 + dp[5]` or combinations | `2` |
| `11` | `1 + dp[6] = 3` using coin `5` | `3` |

One answer is `[5, 5, 1]`.

Final result: `dp[11] = 3`.

## Edge Cases

- `amount == 0` returns `0`.
- No valid combination returns `-1`.
- Duplicate coin values do not change the result.
"""
