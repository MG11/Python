# traverse the prices list and keep track of maxprofit and minPrice.
# minPrice will be the one where we buy stock and if the current num is not minPrice, we try to sell
# stock, if this is greater than maxProfit, we update maxProfit.
# T: O(n), S: O(n)

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minPrice = 10**5
        maxProfit = 0

        for price in prices:
            if price < minPrice:
                minPrice = price
            elif price - minPrice > maxProfit:
                maxProfit = price - minPrice
        return maxProfit

"""
## Problem

Find the maximum profit from one buy and one later sell.

## Algorithm

Track the cheapest price seen so far and the best profit seen so far.
For each price:

- Update `minPrice` if this price is cheaper.
- Otherwise, calculate a possible sell profit and update `maxProfit`.

This works because the best time to buy is the minimum earlier price.

## Complexity

- Time: `O(n)`
- Space: `O(1)`

## Dry Run: `[7, 1, 5, 3, 6, 4]`

| Price | Minimum before sell | Profit candidate | Maximum profit |
|---:|---:|---:|---:|
| `7` | `7` | `-` | `0` |
| `1` | `1` | `-` | `0` |
| `5` | `1` | `5 - 1 = 4` | `4` |
| `3` | `1` | `3 - 1 = 2` | `4` |
| `6` | `1` | `6 - 1 = 5` | `5` |
| `4` | `1` | `4 - 1 = 3` | `5` |

Final result: `maxProfit = 5`.

## Edge Cases

- Falling prices return `0`.
- `[7, 1, 5, 3, 6, 4]` returns `5`.
- An empty or one-item list is not a valid problem case but would return `0`.
"""

