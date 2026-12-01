# 198. House Robber

**Difficulty:** Medium. [Original problem](https://leetcode.com/problems/house-robber/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Choose non-adjacent positions of a nonnegative array to maximize their total value.
Entry point: `rob`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= len(nums) <= 100; 0 <= nums[i] <= 400.

## Examples and edge cases

- Arguments `[[1, 2, 3, 1]]` -> `4`.
- Arguments `[[2, 7, 9, 3, 1]]` -> `12`.
- Arguments `[[4, 1, 1, 4]]` -> `8`.
- Arguments `[[0]]` -> `0`.

## Primary solution

**User accepted; Python3.**
[Accepted submission](https://leetcode.com/problems/house-robber/submissions/1477963619/), displayed date/time `2024-12-13 21:50` (page timezone unspecified); Chrome confirmed **70/70 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

Memoize the best suffix value, comparing taking the current house with skipping it.

O(n) time; O(n) memoization and recursion space.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
