# 697. Degree of an Array

**Difficulty:** Easy. [Original problem](https://leetcode.com/problems/degree-of-an-array/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

The array's degree is its greatest value frequency. Return the shortest contiguous subarray with that same degree.
Entry point: `findShortestSubArray`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= n <= 50000; integers 0..49999.

## Examples and edge cases

- Arguments `[[1, 2, 2, 3, 1]]` -> `2`.
- Arguments `[[1, 2, 2, 3, 1, 4, 2]]` -> `6`.
- Arguments `[[5]]` -> `1`.
- Arguments `[[1, 2, 3]]` -> `1`.

## Primary solution

**Original implementation; Python3.**
Written for this collection after inspecting the live contract. Not submitted to LeetCode and not claimed as previously accepted.

For each value, track frequency and first/last indices. Among values with maximum frequency, minimize the inclusive span.

O(n) expected time; O(U) auxiliary space for U distinct values.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
