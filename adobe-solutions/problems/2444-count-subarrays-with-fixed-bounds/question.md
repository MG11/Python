# 2444. Count Subarrays With Fixed Bounds

**Hard** | [Actual LeetCode question](https://leetcode.com/problems/count-subarrays-with-fixed-bounds/description/)

**Original paraphrase**, verified through signed-in Copilot Browser on
December 2, 2026. Follow the link for the full statement.

## Input and output

`countSubarrays(nums, minK, maxK) -> int` counts contiguous, nonempty intervals
whose smallest value is exactly `minK` and largest is exactly `maxK`.
An interval must contain both bounds, not merely stay between them.

## Constraints

Array length 2..100000; array values and both bounds 1..1000000.
Equal bounds are allowed. The displayed constraints do not require
`minK <= maxK`; reversed bounds cannot produce a valid interval.

## Original examples and boundaries

`nums=[2,4,2,6], minK=2, maxK=4 -> 3`: the valid intervals are the first
two entries, the middle two entries, and the first three entries.
`[3,3,3], minK=maxK=3 -> 6`. Out-of-range values split the array.

## Solution and evidence

[Original Python3 solution](solution.py) | [Explanation and dry run](README.md).
Last-occurrence scan: `O(n)` time, `O(1)` auxiliary space.
Local results: [validation.json](../../validation.json); no acceptance claim.
