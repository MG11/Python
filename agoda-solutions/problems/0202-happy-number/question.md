# 202. Happy Number

**Difficulty:** Easy. [Original problem](https://leetcode.com/problems/happy-number/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Repeatedly replace a positive integer by the sum of squared decimal digits. Return whether it reaches one rather than entering another cycle.
Entry point: `isHappy`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= n <= 2147483647.

## Examples and edge cases

- Arguments `[19]` -> `true`.
- Arguments `[2]` -> `false`.
- Arguments `[1]` -> `true`.
- Arguments `[2147483647]` -> `false`.

## Primary solution

**User accepted; C++.**
[Accepted submission](https://leetcode.com/problems/happy-number/submissions/606125812/), displayed date/time `2021-12-24 00:51` (page timezone unspecified); Chrome confirmed **402/402 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

The user's C++ uses Floyd's slow/fast cycle detection on the digit-square transformation.

O(log n) initial digit work followed by a bounded-state cycle search for this input domain; O(1) auxiliary space.

Source file: [solution.cpp](solution.cpp).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
