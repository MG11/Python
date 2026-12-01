# 1921. Eliminate Maximum Number of Monsters

**Difficulty:** Medium. [Original problem](https://leetcode.com/problems/eliminate-maximum-number-of-monsters/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Monsters approach with distance dist[i] and speed speed[i]. Shoot one at integer minutes starting at zero. Arrival at the same instant as a shot loses before the shot. Return the maximum kills.
Entry point: `eliminateMaximum`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= n <= 100000; equally sized arrays; distance and speed both 1..100000.

## Examples and edge cases

- Arguments `[[1, 3, 4], [1, 1, 1]]` -> `3`.
- Arguments `[[1, 1, 2, 3], [1, 1, 1, 1]]` -> `1`.
- Arguments `[[3, 2, 4], [5, 3, 2]]` -> `1`.
- Arguments `[[1, 2], [1, 2]]` -> `1`.

## Primary solution

**User accepted; Python3.**
[Accepted submission](https://leetcode.com/problems/eliminate-maximum-number-of-monsters/submissions/2205518052/), displayed date/time `2026-11-29 08:53` (page timezone unspecified); Chrome confirmed **131/131 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

Sort arrival times and shoot earliest arrivals first. The ith shot succeeds only if that arrival time is strictly greater than i.

O(n log n) time; O(n) auxiliary space.

Source file: [solution.py](solution.py).

## Important note

The accepted implementation uses floating-point arrival times. Integer deadlines (dist - 1) // speed avoid rounding in generalized larger constraints.

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
