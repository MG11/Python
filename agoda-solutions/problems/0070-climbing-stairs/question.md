# 70. Climbing Stairs

**Difficulty:** Easy. [Original problem](https://leetcode.com/problems/climbing-stairs/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Count sequences of one-step and two-step moves that climb exactly n stairs.
Entry point: `climbStairs`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= n <= 45.

## Examples and edge cases

- Arguments `[2]` -> `2`.
- Arguments `[3]` -> `3`.
- Arguments `[1]` -> `1`.
- Arguments `[45]` -> `1836311903`.

## Primary solution

**User accepted; Python3.**
[Accepted submission](https://leetcode.com/problems/climbing-stairs/submissions/638822117/), displayed date/time `2022-02-11 01:46` (page timezone unspecified); Chrome confirmed **45/45 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

Maintain the previous two counts; the count for the next stair is their sum.

O(n) time; O(1) auxiliary space.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
