class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for i in range(len(prices)):
            if i == 0:
                continue
            if(prices[i] > prices[i-1]):
                profit = profit + prices[i] - prices[i-1]
        return profit

"""
## Problem

Maximize profit when unlimited buy/sell transactions are allowed.

## Algorithm

Whenever today's price is higher than yesterday's price, sell yesterday and
buy today or, equivalently, add today's upward price change to the profit.
Adding every upward difference captures the profit from each rising segment.

## Example

`[7, 1, 5, 3, 6, 4]` has upward gains `(5 - 1) + (6 - 3) = 7`.

## Complexity

- Time: `O(n)`
- Space: `O(1)`

## Dry Run: `[7, 1, 5, 3, 6, 4]`

| Day pair | Compare | Profit added |
|---|---|---:|
| `7 -> 1` | `1 < 7` | `0` |
| `1 -> 5` | `5 > 1` | `5 - 1 = 4` |
| `5 -> 3` | `3 < 5` | `0` |
| `3 -> 6` | `6 > 3` | `6 - 3 = 3` |
| `6 -> 4` | `4 < 6` | `0` |

Total profit: `4 + 3 = 7`.

## Edge Cases

- Falling prices return `0`.
- `[1, 2, 3, 4]` returns `3`.
- `[3, 3, 3]` returns `0`.
"""

        
