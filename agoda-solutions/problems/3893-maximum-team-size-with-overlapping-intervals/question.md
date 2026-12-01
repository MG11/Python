# 3893. Maximum Team Size with Overlapping Intervals

**Difficulty:** Medium. [Original problem](https://leetcode.com/problems/maximum-team-size-with-overlapping-intervals/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Employees have closed intervals [startTime[i], endTime[i]]. A valid team contains a member overlapping every other member. Return the largest team; teammates need not all overlap each other.
Entry point: `maximumTeamSize`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= n <= 100000; arrays have equal length; 0 <= startTime[i] <= endTime[i] <= 1000000000. Sharing an endpoint counts as overlap.

## Examples and edge cases

- Arguments `[[1, 2, 3], [4, 5, 6]]` -> `3`.
- Arguments `[[2, 5, 8], [3, 7, 9]]` -> `1`.
- Arguments `[[3, 4, 6], [8, 5, 7]]` -> `3`.
- Arguments `[[1, 2], [2, 3]]` -> `2`.
- Arguments `[[0], [0]]` -> `1`.

## Primary solution

**Original implementation; Python3.**
Written for this collection after inspecting the live contract. Not submitted to LeetCode and not claimed as previously accepted.

For each candidate center [s,e], count starts <= e minus ends < s using binary searches on sorted endpoint arrays. This counts every interval overlapping the center, including itself.

O(n log n) time; O(n) auxiliary space.

Source file: [solution.py](solution.py).

## Important note

A central employee must overlap each teammate; the entire team need not share one common instant.

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
