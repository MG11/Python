# 875. Koko Eating Bananas

**Difficulty:** Medium. [Original problem](https://leetcode.com/problems/koko-eating-bananas/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Choose the smallest positive integer eating rate to finish all banana piles within h hours. Each hour operates on only one pile, even if that pile finishes early.
Entry point: `minEatingSpeed`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= pile count <= 10000; pile count <= h <= 1000000000; pile sizes 1..1000000000.

## Examples and edge cases

- Arguments `[[3, 6, 7, 11], 8]` -> `4`.
- Arguments `[[30, 11, 23, 4, 20], 5]` -> `30`.
- Arguments `[[30, 11, 23, 4, 20], 6]` -> `23`.
- Arguments `[[1000000000], 1000000000]` -> `1`.

## Primary solution

**User accepted; Python3.**
[Accepted submission](https://leetcode.com/problems/koko-eating-bananas/submissions/2205576548/), displayed date/time `2026-11-29 10:20` (page timezone unspecified); Chrome confirmed **130/130 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

Binary-search speed between one and the largest pile. Feasibility sums the per-pile ceiling of size divided by speed.

O(n log(max(piles))) time; O(1) auxiliary space.

Source file: [solution.py](solution.py).

## Important note

The LeetCode environment supplies math. Integer ceiling division is an alternative that avoids floating point.

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
