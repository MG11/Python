# 1048. Longest String Chain

**Difficulty:** Medium. [Original problem](https://leetcode.com/problems/longest-string-chain/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Return the longest chain of supplied words where each next word inserts exactly one letter into its predecessor without reordering existing letters.
Entry point: `longestStrChain`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= word count <= 1000; word lengths 1..16; lowercase English letters. A single word is a chain.

## Examples and edge cases

- Arguments `[["a", "b", "ba", "bca", "bda", "bdca"]]` -> `4`.
- Arguments `[["xbc", "pcxbcf", "xb", "cxbc", "pcxbc"]]` -> `5`.
- Arguments `[["abcd", "dbqca"]]` -> `1`.
- Arguments `[["a", "a", "ab"]]` -> `2`.

## Primary solution

**Original implementation; Python3.**
Written for this collection after inspecting the live contract. Not submitted to LeetCode and not claimed as previously accepted.

Process words by increasing length. Delete each possible character to look up the best predecessor chain, then retain the best length for the current word.

O(N log N + N*L^2) time, accounting for string slicing and hashing; O(N*L) storage.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
