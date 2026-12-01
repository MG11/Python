# 1209. Remove All Adjacent Duplicates in String II

**Difficulty:** Medium. [Original problem](https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string-ii/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Repeatedly remove runs of k identical adjacent letters, concatenating the sides after each removal. Return the unique final string.
Entry point: `removeDuplicates`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= len(s) <= 100000; 2 <= k <= 10000; lowercase English letters.

## Examples and edge cases

- Arguments `["abcd", 2]` -> `"abcd"`.
- Arguments `["deeedbbcccbdaa", 3]` -> `"aa"`.
- Arguments `["pbbcggttciiippooaais", 2]` -> `"ps"`.
- Arguments `["aaaa", 2]` -> `""`.

## Primary solution

**Original implementation; Python3.**
Written for this collection after inspecting the live contract. Not submitted to LeetCode and not claimed as previously accepted.

Keep a stack of character/count runs. Pop a run at count k; this naturally exposes earlier runs for cascading removals.

O(n) time; O(n) auxiliary space.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
