# 55. Jump Game

**Difficulty:** Medium. [Original problem](https://leetcode.com/problems/jump-game/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Start at index zero; nums[i] is the maximum forward jump from i. Decide whether the last index is reachable.
Entry point: `canJump`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= len(nums) <= 10000; 0 <= nums[i] <= 100000.

## Examples and edge cases

- Arguments `[[2, 3, 1, 1, 4]]` -> `true`.
- Arguments `[[3, 2, 1, 0, 4]]` -> `false`.
- Arguments `[[0]]` -> `true`.
- Arguments `[[0, 1]]` -> `false`.

## Primary solution

**User accepted; Python3.**
[Accepted submission](https://leetcode.com/problems/jump-game/submissions/1333241601/), displayed date/time `2024-07-25 22:21` (page timezone unspecified); Chrome confirmed **172/172 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

Scan backwards and move the target left whenever an earlier position can reach the current target.

O(n) time; O(1) auxiliary space.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
