# 739. Daily Temperatures

**Difficulty:** Medium. [Original problem](https://leetcode.com/problems/daily-temperatures/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

For every day's temperature, return how many days until a strictly warmer day; use zero if none exists.
Entry point: `dailyTemperatures`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= len(temperatures) <= 100000; temperatures 30..100.

## Examples and edge cases

- Arguments `[[73, 74, 75, 71, 69, 72, 76, 73]]` -> `[1, 1, 4, 2, 1, 1, 0, 0]`.
- Arguments `[[30, 40, 50, 60]]` -> `[1, 1, 1, 0]`.
- Arguments `[[50, 50]]` -> `[0, 0]`.

## Primary solution

**User accepted; Python3.**
[Accepted submission](https://leetcode.com/problems/daily-temperatures/submissions/2205542725/), displayed date/time `2026-11-29 09:17` (page timezone unspecified); Chrome confirmed **48/48 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

Keep unresolved indices in a decreasing-temperature stack. A warmer day resolves all smaller temperatures on the top.

O(n) time; O(n) auxiliary space, excluding output.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
