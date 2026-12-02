# 162. Find Peak Element

**Medium** | [Actual LeetCode question](https://leetcode.com/problems/find-peak-element/description/)

**Original paraphrase**, verified through signed-in Copilot Browser on
December 2, 2026. Follow the link for the full statement.

## Input and output

`findPeakElement(nums) -> int` returns the index of any element strictly
larger than its immediate neighbors. Imagine values just outside either
end are negative infinity, so an endpoint may be a peak.
The required running time is `O(log n)`, and the array need not be unimodal.

## Constraints

Length 1..1000; signed 32-bit integer values.
Adjacent array elements always differ.

## Original examples and boundaries

`[2,5,3,7,4] -> 1` or `3`. `[9] -> 0`.
Strictly increasing/decreasing arrays have a peak at an endpoint.

## Solution and evidence

[Original Python3 solution](solution.py) | [Explanation and dry run](README.md).
Binary search on slope: `O(log n)` time, `O(1)` auxiliary space.
Local results: [validation.json](../../validation.json); no acceptance claim.
