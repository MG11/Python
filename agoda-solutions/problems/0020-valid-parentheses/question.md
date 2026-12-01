# 20. Valid Parentheses

**Difficulty:** Easy. [Original problem](https://leetcode.com/problems/valid-parentheses/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Decide whether a bracket-only string closes each opener with the correct type and proper nesting.
Entry point: `isValid`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= len(s) <= 10000; characters are ()[]{} only.

## Examples and edge cases

- Arguments `["()[]{}"]` -> `true`.
- Arguments `["([])"]` -> `true`.
- Arguments `["([)]"]` -> `false`.
- Arguments `["]"]` -> `false`.

## Primary solution

**User accepted; Python3.**
[Accepted submission](https://leetcode.com/problems/valid-parentheses/submissions/2123043311/), displayed date/time `2026-08-28 21:31` (page timezone unspecified); Chrome confirmed **103/103 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

Use a stack: pop a matching opener for a closer, otherwise retain the unmatched character. Valid input leaves an empty stack.

O(n) time; O(n) auxiliary space.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
