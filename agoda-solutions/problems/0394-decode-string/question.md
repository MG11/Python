# 394. Decode String

**Difficulty:** Medium. [Original problem](https://leetcode.com/problems/decode-string/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Expand a valid encoding with nested k[...] repetitions and plain lowercase letters. Digits are repetition counts, not output characters.
Entry point: `decodeString`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= encoded length <= 30; counts 1..300; decoded length <= 100000; balanced brackets and valid syntax are guaranteed.

## Examples and edge cases

- Arguments `["3[a]2[bc]"]` -> `"aaabcbc"`.
- Arguments `["3[a2[c]]"]` -> `"accaccacc"`.
- Arguments `["2[abc]3[cd]ef"]` -> `"abcabccdcdcdef"`.
- Arguments `["10[a]"]` -> `"aaaaaaaaaa"`.

## Primary solution

**User accepted; Python3.**
[Accepted submission](https://leetcode.com/problems/decode-string/submissions/2205561175/), displayed date/time `2026-11-29 09:43` (page timezone unspecified); Chrome confirmed **36/36 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

Push characters; at each closing bracket, recover the segment and multi-digit count, then push its expansion.

O(L + D*M) time in the worst case, where L is input length, D nesting depth, and M decoded length; O(L+M) space.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
