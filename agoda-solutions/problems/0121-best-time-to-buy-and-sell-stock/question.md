# 121. Best Time to Buy and Sell Stock

**Difficulty:** Easy. [Original problem](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Return the greatest profit from at most one stock purchase followed by a sale on a later day. Return zero if no profitable trade exists.
Entry point: `maxProfit`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= len(prices) <= 100000; 0 <= prices[i] <= 10000.

## Examples and edge cases

- Arguments `[[7, 1, 5, 3, 6, 4]]` -> `5`.
- Arguments `[[7, 6, 4, 3, 1]]` -> `0`.
- Arguments `[[0]]` -> `0`.

## Primary solution

**User accepted; Python3.**
[Accepted submission](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/submissions/2205548348/), displayed date/time `2026-11-29 09:23` (page timezone unspecified); Chrome confirmed **213/213 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

Remember the lowest earlier price and the best profit from selling at each current price.

O(n) time; O(1) auxiliary space.

Source file: [solution.py](solution.py).

## Important note

The preserved source comment says O(n) space; the implementation actually uses O(1) auxiliary space.

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
