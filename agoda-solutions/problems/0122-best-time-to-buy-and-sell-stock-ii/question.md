# 122. Best Time to Buy and Sell Stock II

**Difficulty:** Medium. [Original problem](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Maximize profit with repeated buying and selling while holding at most one share. Transactions on the same day are allowed; there is no fee or cooldown.
Entry point: `maxProfit`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= len(prices) <= 30000; prices 0..10000.

## Examples and edge cases

- Arguments `[[7, 1, 5, 3, 6, 4]]` -> `7`.
- Arguments `[[1, 2, 3, 4, 5]]` -> `4`.
- Arguments `[[7, 6, 4, 3, 1]]` -> `0`.

## Primary solution

**User accepted; Python3.**
[Accepted submission](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/submissions/1328266198/), displayed date/time `2024-07-21 14:36` (page timezone unspecified); Chrome confirmed **200/200 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

Collect every positive day-to-day increase, equivalent to buying and selling each rising segment.

O(n) time; O(1) auxiliary space.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
