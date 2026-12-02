# 121. Best Time to Buy and Sell Stock

[Question](question.md) | [Solution](solution.py)

## Approach

Scan prices once, retaining the lowest price seen and the best profit from
selling after that low. A newly lower price becomes the future buy candidate;
otherwise consider selling at the current price. Keeping the best profit
at zero allows choosing no transaction.

## DP state / transition

Not a DP table or recurrence implementation: this is a running-minimum scan.

- Initialize `minPrice = 10**5`, `maxProfit = 0`. The sentinel exceeds the
  allowed maximum price, 10000.
- If `price < minPrice`, set `minPrice = price`.
- Otherwise, if `price - minPrice > maxProfit`, update `maxProfit`.
- Return `maxProfit`.

The `elif` means a new minimum does not also evaluate a sell that day.
After each iteration the two scalars represent the lowest price and greatest
valid single-transaction profit within the processed prefix.

## Dry run

For `[7,1,5,3,6,4]`:

| Step / price | Minimum before | Action / sell candidate | Minimum after | `maxProfit` after |
|---|---:|---|---:|---:|
| Initialize | - | Set sentinel and zero profit | 100000 | 0 |
| Day 0 / 7 | 100000 | New minimum; no sell check | 7 | 0 |
| Day 1 / 1 | 7 | New minimum; no sell check | 1 | 0 |
| Day 2 / 5 | 1 | `5 - 1 = 4`; improve | 1 | 4 |
| Day 3 / 3 | 1 | `3 - 1 = 2`; keep best | 1 | 4 |
| Day 4 / 6 | 1 | `6 - 1 = 5`; improve | 1 | 5 |
| Day 5 / 4 | 1 | `4 - 1 = 3`; keep best | 1 | 5 |
| Return | 1 | Buy at 1, later sell at 6 | 1 | 5 |

Result: `5`.

## Complexity

Time is `O(n)` and auxiliary space is `O(1)`. The preserved initial source
comment says `S: O(n)`, but the actual code stores only two scalar values and
does not copy or slice `prices`.

## Edge cases

- `[7,6,4,3,1]` continually updates the minimum and returns `0`.
- `[0]` returns `0`: one day is valid but cannot provide a later sale.
- Equal prices yield zero gain and cannot improve the best profit.
- An empty list, mentioned in source comments, would return `0` but is excluded.
  The comment's suggestion that one-item lists are invalid is incorrect:
  the constraint is `len(prices) >= 1`.
- Prices above the stated maximum are excluded; the fixed sentinel relies on
  the documented price range.
