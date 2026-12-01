# 1331. Rank Transform of an Array

**Difficulty:** Easy. [Original problem](https://leetcode.com/problems/rank-transform-of-an-array/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Replace each value by its smallest possible one-based rank among the array's distinct sorted values. Equal values share a rank; keep original element order.
Entry point: `arrayRankTransform`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

0 <= len(arr) <= 100000; values in [-1000000000,1000000000].

## Examples and edge cases

- Arguments `[[40, 10, 20, 30]]` -> `[4, 1, 2, 3]`.
- Arguments `[[100, 100, 100]]` -> `[1, 1, 1]`.
- Arguments `[[]]` -> `[]`.
- Arguments `[[-10, 0, -10]]` -> `[1, 2, 1]`.

## Primary solution

**Original implementation; Python3.**
Written for this collection after inspecting the live contract. Not submitted to LeetCode and not claimed as previously accepted.

Sort distinct values, assign ranks in a map, and map the original array.

O(n + U log U) expected time; O(U) auxiliary space, excluding output.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
