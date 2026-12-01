# 1200. Minimum Absolute Difference

**Difficulty:** Easy. [Original problem](https://leetcode.com/problems/minimum-absolute-difference/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Find all ascending pairs of distinct array values with the smallest absolute difference. Return pairs in lexicographically ascending order.
Entry point: `minimumAbsDifference`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

2 <= len(arr) <= 100000; distinct integers in [-1000000,1000000].

## Examples and edge cases

- Arguments `[[4, 2, 1, 3]]` -> `[[1, 2], [2, 3], [3, 4]]`.
- Arguments `[[1, 3, 6, 10, 15]]` -> `[[1, 3]]`.
- Arguments `[[-4, -1, 2]]` -> `[[-4, -1], [-1, 2]]`.

## Primary solution

**User accepted; Python3.**
[Accepted submission](https://leetcode.com/problems/minimum-absolute-difference/submissions/2205518679/), displayed date/time `2026-11-29 08:54` (page timezone unspecified); Chrome confirmed **39/39 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

Sort, find the minimum adjacent gap, and collect every adjacent pair with that gap.

O(n log n) time; O(n) auxiliary space for the sorted copy, excluding output.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
