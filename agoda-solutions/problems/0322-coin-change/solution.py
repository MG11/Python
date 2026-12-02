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

## Dry Run: `coins = [1, 2]`, `amount = 3`

`dp[j]` stores the minimum number of coins needed to make amount `j`.
Initialize unreachable amounts to `amount + 1 = 4`, then set `dp[0] = 0`:

```text
Amount:  0  1  2  3
dp:     [0, 4, 4, 4]
```

### Outer loop: `i = 0`, coin = `1`

| `j` | Update | `dp` afterward |
|---|---|---|
| 1 | `dp[1] = min(4, dp[0] + 1) = 1` | `[0, 1, 4, 4]` |
| 2 | `dp[2] = min(4, dp[1] + 1) = 2` | `[0, 1, 2, 4]` |
| 3 | `dp[3] = min(4, dp[2] + 1) = 3` | `[0, 1, 2, 3]` |

Using only coin `1`, amount `3` needs `1 + 1 + 1`.

### Outer loop: `i = 1`, coin = `2`

| `j` | Update | `dp` afterward |
|---|---|---|
| 1 | Skip: `2 > 1` | `[0, 1, 2, 3]` |
| 2 | `dp[2] = min(2, dp[0] + 1) = 1` | `[0, 1, 1, 3]` |
| 3 | `dp[3] = min(3, dp[1] + 1) = 2` | `[0, 1, 1, 2]` |

Return `dp[-1] = 2`, using `1 + 2 = 3`.

Scanning amounts left to right allows the same coin to be reused: smaller
amounts are updated before larger ones. For example, with coin `1`, computing
`dp[2]` uses the just-updated `dp[1]`.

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
