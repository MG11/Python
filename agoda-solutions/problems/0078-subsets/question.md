# 78. Subsets

**Difficulty:** Medium. [Original problem](https://leetcode.com/problems/subsets/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Return every subset of distinct input integers, including the empty subset. No duplicates; result order is irrelevant.
Entry point: `subsets`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= n <= 10; values in [-10,10]; all input values differ.

## Examples and edge cases

- Arguments `[[1, 2, 3]]` -> `[[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]`.
- Arguments `[[0]]` -> `[[], [0]]`.

## Primary solution

**User accepted; C++.**
[Accepted submission](https://leetcode.com/problems/subsets/submissions/609298575/), displayed date/time `2021-12-30 00:33` (page timezone unspecified); Chrome confirmed **10/10 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

The active C++ Solution uses backtracking: record the current subset, choose each remaining index, recurse, and undo the choice.

O(n*2^n) time and output space; O(n) recursion/current-subset auxiliary space.

Source file: [solution.cpp](solution.cpp).

## Important note

Three classes were present in the accepted submission; Solution is the judge entry point. Instantiate a fresh object per call, as the judge does, because the result is a member.

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
