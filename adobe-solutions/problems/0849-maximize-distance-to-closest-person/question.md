# 849. Maximize Distance to Closest Person

**Medium** | [Actual LeetCode question](https://leetcode.com/problems/maximize-distance-to-closest-person/description/)

**Original paraphrase**, verified through signed-in Copilot Browser on
December 2, 2026. Follow the link for the full statement.

## Input and output

`maxDistToClosest(seats) -> int`: choose an empty seat in a linear row to
maximize its distance to the nearest occupied seat. Return the distance,
not the seat index. Values 0 and 1 mean empty and occupied respectively.
Distance is the absolute difference between seat indices.

## Constraints

Length 2..20000. At least one seat is occupied and at least one is empty.

## Original examples and boundaries

`[0,0,1,0,0,0,0,1,0] -> 2`.
`[0,0,0,1] -> 3`. Leading/trailing gaps differ from gaps bounded on both sides.

## Solution and evidence

[Primary zero-run Python3 solution](solution.py) |
[Explanation and dry run](README.md).
Requested on December 3, 2026; locally validated, not submitted to LeetCode.
Scan all zero-runs: use the whole run length at an endpoint, or
`(length + 1) // 2` between two people. Compare achievable distances rather
than simply choosing the longest run. Time `O(n)`, auxiliary space `O(1)`.

Your [preserved accepted two-pass solution](solution_accepted.py) is retained
separately, using `O(n)` time and `O(n)` auxiliary space.
[Accepted submission](https://leetcode.com/problems/maximize-distance-to-closest-person/submissions/2208122830/),
displayed `Dec 02, 2026 23:22` (timezone unspecified), **82/82 testcases passed**.
Retrieved through authorized Copilot Browser on December 2, 2026.
Only rendered line numbers and trailing whitespace were removed.

Local results: [validation.json](../../validation.json); separate from acceptance.
