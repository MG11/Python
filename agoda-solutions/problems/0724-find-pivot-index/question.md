# 724. Find Pivot Index

**Difficulty:** Easy. [Original problem](https://leetcode.com/problems/find-pivot-index/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Return the leftmost index whose strictly-left sum equals its strictly-right sum; return -1 when none exists. Missing edge-side elements sum to zero.
Entry point: `pivotIndex`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= len(nums) <= 10000; values in [-1000,1000]. Equivalent to Find the Middle Index in Array.

## Examples and edge cases

- Arguments `[[1, 7, 3, 6, 5, 6]]` -> `3`.
- Arguments `[[1, 2, 3]]` -> `-1`.
- Arguments `[[2, 1, -1]]` -> `0`.
- Arguments `[[0, 0, 0]]` -> `0`.

## Primary solution

**Original implementation; Python3.**
Written for this collection after inspecting the live contract. Not submitted to LeetCode and not claimed as previously accepted.

Compute the total once, then test leftSum == total-leftSum-currentValue in a left-to-right scan.

O(n) time; O(1) auxiliary space.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
