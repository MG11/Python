# 5. Longest Palindromic Substring

**Medium** | [Actual LeetCode question](https://leetcode.com/problems/longest-palindromic-substring/description/)

**Original paraphrase**, verified through signed-in Copilot Browser on
December 2, 2026. Follow the link for the full statement.

## Input and output

`longestPalindrome(s) -> str` returns a longest contiguous portion of `s`
that reads identically in both directions. Return the substring itself,
not its length or a noncontiguous subsequence. Any longest answer is valid
when there is a tie. Comparisons are case-sensitive.

## Constraints

Length 1..1000; characters are English letters and digits.

## Original examples and boundaries

`"cabaq" -> "aba"`, `"zaabbq" -> "aa"` or `"bb"`,
`"7777" -> "7777"`. Cover both even and odd lengths.

## Solution and evidence

[Preserved user-accepted Python3 solution](solution.py) |
[Explanation and dry run](README.md).
[Accepted submission](https://leetcode.com/problems/longest-palindromic-substring/submissions/2120687528/),
displayed `Aug 26, 2026 16:11` (timezone unspecified), **144/144 testcases passed**.
Retrieved through authorized Copilot Browser on December 2, 2026.
Only rendered line numbers and trailing whitespace were removed.

Center expansion: `O(n^2)` time, `O(n)` peak string storage including
intermediate/returned slices; constant scalar state.
Local results: [validation.json](../../validation.json); separate from acceptance.
