# 300. Longest Increasing Subsequence

**Difficulty:** Medium. [Original problem](https://leetcode.com/problems/longest-increasing-subsequence/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Return the maximum length of a strictly increasing subsequence, which may skip elements but preserves their order.
Entry point: `lengthOfLIS`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= len(nums) <= 2500; values in [-10000,10000]. Follow-up: O(n log n) time.

## Examples and edge cases

- Arguments `[[10, 9, 2, 5, 3, 7, 101, 18]]` -> `4`.
- Arguments `[[0, 1, 0, 3, 2, 3]]` -> `4`.
- Arguments `[[7, 7, 7]]` -> `1`.

## Primary solution

**User accepted; Python3.**
[Accepted submission](https://leetcode.com/problems/longest-increasing-subsequence/submissions/2147695973/), displayed date/time `2026-09-20 18:34` (page timezone unspecified); Chrome confirmed **57/57 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

The user's DP finds the best increasing subsequence starting at each position by checking later larger elements.

O(n^2) time; O(n) auxiliary space.

Source file: [solution.py](solution.py).

## Important note

The preserved O(n^2) DP is accepted but does not satisfy the optional O(n log n) follow-up. Use binary-searched minimum tails for that follow-up.

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
