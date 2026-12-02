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

[Original Python3 solution](solution.py) | [Explanation and dry run](README.md).
Center expansion: `O(n^2)` time, `O(1)` auxiliary space excluding the
returned substring.
Local results: [validation.json](../../validation.json); no acceptance claim.
