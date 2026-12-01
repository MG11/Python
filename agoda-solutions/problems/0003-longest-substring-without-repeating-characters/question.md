# 3. Longest Substring Without Repeating Characters

**Difficulty:** Medium. [Original problem](https://leetcode.com/problems/longest-substring-without-repeating-characters/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Return the length of the longest contiguous substring with no repeated character; a subsequence does not count.
Entry point: `lengthOfLongestSubstring`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

0 <= len(s) <= 100000; English letters, digits, symbols, and spaces.

## Examples and edge cases

- Arguments `["abcabcbb"]` -> `3`.
- Arguments `["pwwkew"]` -> `3`.
- Arguments `[""]` -> `0`.
- Arguments `["abba"]` -> `2`.

## Primary solution

**User accepted; Python3.**
[Accepted submission](https://leetcode.com/problems/longest-substring-without-repeating-characters/submissions/2203817751/), displayed date/time `2026-11-26 15:36` (page timezone unspecified); Chrome confirmed **1036/1036 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

Advance a sliding-window boundary past the previous occurrence of a duplicate. Occurrences outside the current window must not move the boundary backwards.

O(n) time; O(min(n, alphabet size)) auxiliary space.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
