# 322. Coin Change

**Difficulty:** Medium. [Original problem](https://leetcode.com/problems/coin-change/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Use unlimited coins of supplied positive denominations to form amount using as few coins as possible. Return -1 if impossible.
Entry point: `coinChange`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= coin types <= 12; each denomination 1..2147483647; 0 <= amount <= 10000.

## Examples and edge cases

- Arguments `[[1, 2, 5], 11]` -> `3`.
- Arguments `[[2], 3]` -> `-1`.
- Arguments `[[1], 0]` -> `0`.
- Arguments `[[2, 5], 4]` -> `2`.

## Primary solution

**User accepted; Python3.**
[Accepted submission](https://leetcode.com/problems/coin-change/submissions/656989711/), displayed date/time `2022-03-10 10:27` (page timezone unspecified); Chrome confirmed **188/188 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

An ascending amount DP updates the minimum count for each denomination, permitting unlimited reuse.

O(coinTypes*amount) time; O(amount) auxiliary space.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
