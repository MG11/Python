# 767. Reorganize String

**Difficulty:** Medium. [Original problem](https://leetcode.com/problems/reorganize-string/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Rearrange all characters so adjacent positions differ. Any valid arrangement is accepted; return an empty string if impossible.
Entry point: `reorganizeString`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= len(s) <= 500; lowercase English letters.

## Examples and edge cases

- Arguments `["aab"]` -> `"aba"`.
- Arguments `["aaab"]` -> `""`.
- Arguments `["a"]` -> `"a"`.
- Arguments `["aaabbc"]` -> any valid rearrangement.
- Arguments `["vvvlo"]` -> any valid rearrangement.

## Primary solution

**Original implementation; Python3.**
Written for this collection after inspecting the live contract. Not submitted to LeetCode and not claimed as previously accepted.

Reject when the most frequent character exceeds ceil(n/2). Place character groups in descending frequency into even positions, then odd positions, separating repeats.

O(n + A log A) time; O(n+A) space including output storage. A <= 26, so time is linear in n.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
