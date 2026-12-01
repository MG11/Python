# 63. Unique Paths II

**Difficulty:** Medium. [Original problem](https://leetcode.com/problems/unique-paths-ii/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Count paths from the top-left to bottom-right of a binary obstacle grid, moving only right or down and never entering a 1 cell.
Entry point: `uniquePathsWithObstacles`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= rows, columns <= 100; cells are 0 or 1; the answer is at most 2000000000.

## Examples and edge cases

- Arguments `[[[0, 0, 0], [0, 1, 0], [0, 0, 0]]]` -> `2`.
- Arguments `[[[0, 1], [0, 0]]]` -> `1`.
- Arguments `[[[1]]]` -> `0`.
- Arguments `[[[0]]]` -> `1`.

## Primary solution

**User accepted; Python3.**
[Accepted submission](https://leetcode.com/problems/unique-paths-ii/submissions/638818069/), displayed date/time `2022-02-11 01:38` (page timezone unspecified); Chrome confirmed **41/41 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

Maintain one DP row. Free cells combine counts from above and left; obstacles reset the count to zero.

O(rows*columns) time; O(columns) auxiliary space.

Source file: [solution.py](solution.py).

## Important note

The accepted source includes a debug print. The local harness records stdout separately without changing the source.

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
