# 322. Coin Change

[Question](question.md) | [Solution](solution.py)

## Approach

Process each denomination, updating amounts in ascending order. Smaller amounts
already updated during the same pass let the current denomination be used
unlimited times. Keep the minimum between the previous answer and one more coin
than the best answer for the remaining amount.

## DP state / transition

`dp[j]` is the fewest coins for amount `j` using denominations processed so far.
Initialize `dp[0] = 0` and all other entries to sentinel `amount + 1`.
For each coin, for `j = 1..amount`, if `coin <= j`, update
`dp[j] = min(dp[j], dp[j-coin] + 1)`. Otherwise leave the entry unchanged.
Return `dp[-1]`, or `-1` if it is still the sentinel. Positive denominations
make `amount + 1` larger than any feasible minimum.

## Dry run

Reuse the complete example from the solution comments:
`coins = [1,2]`, `amount = 3`. Initially:

| Amount | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| `dp` | 0 | 4 | 4 | 4 |

### First coin pass: `i = 0`, coin = 1

| `j` | Update | `dp` afterward |
|---|---|---|
| 1 | `dp[1] = min(4, dp[0] + 1) = 1` | `[0,1,4,4]` |
| 2 | `dp[2] = min(4, dp[1] + 1) = 2` | `[0,1,2,4]` |
| 3 | `dp[3] = min(4, dp[2] + 1) = 3` | `[0,1,2,3]` |

Using only coin 1, amount 3 requires `1 + 1 + 1`. Notice that `dp[2]`
uses the just-updated `dp[1]`.

### Second coin pass: `i = 1`, coin = 2

| `j` | Update | `dp` afterward |
|---|---|---|
| 1 | Skip: `2 > 1` | `[0,1,2,3]` |
| 2 | `dp[2] = min(2, dp[0] + 1) = 1` | `[0,1,1,3]` |
| 3 | `dp[3] = min(3, dp[1] + 1) = 2` | `[0,1,1,2]` |

Return `dp[-1] = 2`, using `1 + 2 = 3`.

## Complexity

For `C` coin types and amount `A`, time is `O(A + C*A + 1)`,
usually written `O(C*A)` for positive `A`. Space is `O(A+1)`.
For `A = 0`, each coin still has an empty inner loop, so time is `O(C)`.
The implementation does not slice or copy DP rows.

## Edge cases

- Amount 0 returns 0, as in the question.
- `[2]` with amount 3 leaves the target unreachable and returns `-1`.
- Coins larger than the current amount are skipped.
- Repeated denominations only repeat work; they do not change the answer.
- Nonpositive denominations and negative amounts are excluded by constraints.
- The source uses `List[int]` without importing `List`; standalone execution
  needs that annotation name supplied by the runner.
