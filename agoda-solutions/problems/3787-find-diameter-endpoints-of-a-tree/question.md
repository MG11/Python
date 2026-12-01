# 3787. Find Diameter Endpoints of a Tree

**Difficulty:** Medium. [Original problem](https://leetcode.com/problems/find-diameter-endpoints-of-a-tree/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Return an n-character binary string marking every node that is an endpoint of at least one longest simple path of the tree. Multiple diameter paths may exist.
Entry point: `findSpecialNodes`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

2 <= n <= 100000; n-1 undirected edges; nodes 0..n-1; a valid tree is guaranteed.

## Examples and edge cases

- Arguments `[3, [[0, 1], [1, 2]]]` -> `"101"`.
- Arguments `[7, [[0, 1], [1, 2], [2, 3], [3, 4], [3, 5], [1, 6]]]` -> `"1000111"`.
- Arguments `[2, [[0, 1]]]` -> `"11"`.
- Arguments `[5, [[0, 1], [0, 2], [0, 3], [0, 4]]]` -> `"01111"`.

## Primary solution

**Original implementation; Python3.**
Written for this collection after inspecting the live contract. Not submitted to LeetCode and not claimed as previously accepted.

Three BFS traversals find a diameter endpoint pair and distances from both. For any node, its eccentricity is the maximum of these two distances; mark it exactly when that maximum equals the diameter.

O(n) time; O(n) auxiliary space. Iterative BFS avoids recursion failure on a long path.

Source file: [solution.py](solution.py).

## Important note

Mark every endpoint of any diameter, not merely the two endpoints found by a single BFS pair.

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
