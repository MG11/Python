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

[Preserved user-accepted Python3 source](solution.py) |
[Corrected variant](solution_fixed.py) | [Explanation and dry run](README.md).
[Accepted submission](https://leetcode.com/problems/find-median-from-data-stream/submissions/1412892534/),
displayed `Oct 06, 2024 00:08` (timezone unspecified), **21/21 testcases passed**.
Retrieved through authorized Copilot Browser on December 2, 2026.
Only rendered line numbers and trailing whitespace were removed.
The judge supplies `heapq`; the local validator does the same.

**Known failure in the preserved source:** `[-8,-5,-4]` returns `-4`, not `-5`.
Its upper-heap branch compares against a negated lower-heap root.
The separate corrected variant changes that comparison to `self.minheap[0]`
and adds a standalone `heapq` import; it has local validation, not acceptance.

Two heaps: `O(log n)` per insertion, `O(1)` per query, `O(n)` space.
Local results and the explicit known-failure record:
[validation.json](../../validation.json).
