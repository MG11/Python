# 75. Sort Colors

**Difficulty:** Medium. [Original problem](https://leetcode.com/problems/sort-colors/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Sort a 0/1/2 array in place without calling a library sorting function. Return no value.
Entry point: `sortColors`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= n <= 300; values are 0, 1, or 2. Follow-up: one pass and constant extra space.

## Examples and edge cases

- Arguments `[[2, 0, 2, 1, 1, 0]]` -> `[0, 0, 1, 1, 2, 2]`.
- Arguments `[[2, 0, 1]]` -> `[0, 1, 2]`.
- Arguments `[[2]]` -> `[2]`.
- Arguments `[[1, 1, 0, 2]]` -> `[0, 1, 1, 2]`.

## Primary solution

**User accepted; Python3.**
[Accepted submission](https://leetcode.com/problems/sort-colors/submissions/608563637/), displayed date/time `2021-12-28 19:53` (page timezone unspecified); Chrome confirmed **87/87 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

The user's implementation first moves zeroes left, then twos right, leaving ones in the middle.

O(n) time in two directional passes; O(1) auxiliary space.

Source file: [solution.py](solution.py).

## Important note

The preserved constant-space solution makes two passes. A Dutch-national-flag partition addresses the optional one-pass follow-up.

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
