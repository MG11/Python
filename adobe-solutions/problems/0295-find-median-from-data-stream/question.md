# 295. Find Median from Data Stream

**Hard** | [Actual LeetCode question](https://leetcode.com/problems/find-median-from-data-stream/description/)

**Original paraphrase**, verified through signed-in Copilot Browser on
December 2, 2026. Follow the link for the full statement.

## Input and output

Implement `MedianFinder()`, `addNum(num) -> None`, and
`findMedian() -> float` for an incrementally arriving integer stream.
The median is the central sorted value for odd count, or the mean of the
two central values for even count. At least one number exists before a
median query.

## Constraints and follow-ups

Values -100000..100000; at most 50000 total add/query calls.
Numerical error up to `1e-5` is accepted.
Optional variants restrict all, or 99%, of values to 0..100.

## Original example and boundaries

Add 8, 2, -1, 5 in that order. Querying after each insertion yields
`8.0, 5.0, 2.0, 3.5`.
Cover negatives, duplicates, and transitions between odd and even counts.

## Solution and evidence

[Original Python3 solution](solution.py) | [Explanation and dry run](README.md).
Two heaps: `O(log n)` per insertion, `O(1)` per query, `O(n)` space.
Local results: [validation.json](../../validation.json); no acceptance claim.
