# 844. Backspace String Compare

**Difficulty:** Easy. [Original problem](https://leetcode.com/problems/backspace-string-compare/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Compare the final texts produced by two strings where # deletes the previous character, and deletion on empty text does nothing.
Entry point: `backspaceCompare`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= len(s), len(t) <= 200; lowercase letters and # only. Follow-up: linear time and constant space.

## Examples and edge cases

- Arguments `["ab#c", "ad#c"]` -> `true`.
- Arguments `["ab##", "c#d#"]` -> `true`.
- Arguments `["a#c", "b"]` -> `false`.
- Arguments `["###", "a##"]` -> `true`.

## Primary solution

**User accepted; Python3.**
[Accepted submission](https://leetcode.com/problems/backspace-string-compare/submissions/2205770849/), displayed date/time `2026-11-29 17:23` (page timezone unspecified); Chrome confirmed **115/115 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

Scan each string backwards using a skip count, yield surviving characters, and compare the two streams including unequal-length endings.

O(len(s)+len(t)) time; O(1) auxiliary space.

Source file: [solution.py](solution.py).

## Important note

The LeetCode environment supplies itertools; the local harness supplies it without editing the user's source.

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
