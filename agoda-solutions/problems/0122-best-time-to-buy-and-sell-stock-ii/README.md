# 122. Best Time to Buy and Sell Stock II

[Question](question.md) | [Solution](solution.py)

## Approach

Collect every positive difference between adjacent days. Consecutive positive
differences telescope to the gain from buying at a rising segment's start
and selling at its end. Skipping nonpositive differences avoids losses.
With unlimited transactions, no fee, and no cooldown, each rise can be taken.

Conceptually, a positive difference corresponds to buying yesterday and selling
today, not selling yesterday and buying today as one source comment states.
The actual code simply accumulates differences; it stores no trades.

## DP state / transition

Not DP: greedy accumulation of local upward changes.

- Initialize `profit = 0`.
- Iterate all indices, explicitly skipping `i == 0`.
- If `prices[i] > prices[i-1]`, add `prices[i] - prices[i-1]` to `profit`.
- Otherwise leave `profit` unchanged.
- Return `profit`.

After processing day `i`, `profit` is the sum of positive adjacent differences
through that day. No holding/cash DP states are allocated.

## Dry run

For `[7,1,5,3,6,4]`:

| Step | Adjacent prices | Test / action | Added | `profit` after |
|---|---|---|---:|---:|
| Initialize | - | Start with zero | 0 | 0 |
| `i = 0` | No previous day | `continue` | 0 | 0 |
| `i = 1` | 7 -> 1 | Price fell; skip | 0 | 0 |
| `i = 2` | 1 -> 5 | Positive difference | 4 | 4 |
| `i = 3` | 5 -> 3 | Price fell; skip | 0 | 4 |
| `i = 4` | 3 -> 6 | Positive difference | 3 | 7 |
| `i = 5` | 6 -> 4 | Price fell; skip | 0 | 7 |
| Return | - | `profit` | - | 7 |

The two profitable segments contribute `(5 - 1) + (6 - 3) = 7`.

## Complexity

Time is `O(n)` and auxiliary space is `O(1)`. Adjacent values are read by
index; no slices, price copies, or transaction lists are built.

## Edge cases

- `[1,2,3,4,5]` adds four gains of one and returns `4`, equivalent to
  one buy at the start and one sell at the end.
- `[7,6,4,3,1]` returns `0`.
- `[3,3,3]`, from source comments, returns `0` because equality is not a rise.
- A one-day input is valid and returns `0`; an empty input is excluded.
- Fees, cooldowns, or a transaction limit would invalidate this greedy rule
  and are not part of this problem.
