# 1739. Building Boxes

**Hard** | [Actual LeetCode question](https://leetcode.com/problems/building-boxes/description/)

**Original paraphrase**, verified through signed-in Copilot Browser on
December 2, 2026. Follow the link for the full statement and illustrations.

## Input and output

`minimumBoxes(n) -> int` places exactly `n` unit cubes in a cubic room with
side length `n`, minimizing how many cubes touch the floor.
Cubes may sit directly on the floor. To stack a cube on another cube,
the lower cube must have each of its four vertical faces adjacent to a
wall or another cube. This side-support condition is in addition to
support from below.

## Constraints

`1 <= n <= 1000000000`.

## Original examples and boundaries

`n=1 -> 1`, `n=5 -> 4`, `n=14 -> 9`.
For 5 cubes, a supported corner stack accommodates 4 with 3 floor cubes;
one additional floor cube accommodates the fifth.

## Solution and evidence

[Original Python3 solution](solution.py) | [Explanation and dry run](README.md).
Greedy triangular layers: `O(n^(1/3))` time and `O(1)` auxiliary space.
Local results: [validation.json](../../validation.json); no acceptance claim.
