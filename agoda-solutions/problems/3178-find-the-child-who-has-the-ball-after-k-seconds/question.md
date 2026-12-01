# 3178. Find the Child Who Has the Ball After K Seconds

**Difficulty:** Easy. [Original problem](https://leetcode.com/problems/find-the-child-who-has-the-ball-after-k-seconds/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Children are numbered 0 through n-1. A ball starts at 0, moves one position each second, and reverses at the endpoints. Return its holder after k seconds.
Entry point: `numberOfChild`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

2 <= n <= 50; 1 <= k <= 50. Same movement problem as Pass the Pillow, but with zero-based output.

## Examples and edge cases

- Arguments `[3, 5]` -> `1`.
- Arguments `[5, 6]` -> `2`.
- Arguments `[4, 2]` -> `2`.
- Arguments `[2, 50]` -> `0`.

## Primary solution

**Original implementation; Python3.**
Written for this collection after inspecting the live contract. Not submitted to LeetCode and not claimed as previously accepted.

Each full traversal lasts n-1 seconds. Divide k into full traversals and an offset, then reflect the offset on odd traversals.

O(1) time and auxiliary space.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
