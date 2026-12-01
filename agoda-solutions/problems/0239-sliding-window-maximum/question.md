# 239. Sliding Window Maximum

**Difficulty:** Hard. [Original problem](https://leetcode.com/problems/sliding-window-maximum/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Return the maximum value of every consecutive length-k window, in window order.
Entry point: `maxSlidingWindow`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= len(nums) <= 100000; values in [-10000,10000]; 1 <= k <= len(nums).

## Examples and edge cases

- Arguments `[[1, 3, -1, -3, 5, 3, 6, 7], 3]` -> `[3, 3, 5, 5, 6, 7]`.
- Arguments `[[1], 1]` -> `[1]`.
- Arguments `[[2, 2, 2], 2]` -> `[2, 2]`.
- Arguments `[[-3, -2, -5], 3]` -> `[-2]`.

## Primary solution

**User accepted; Python3.**
[Accepted submission](https://leetcode.com/problems/sliding-window-maximum/submissions/2169891361/), displayed date/time `2026-10-12 11:30` (page timezone unspecified); Chrome confirmed **53/53 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

Use a monotone deque of indices: remove smaller trailing candidates and expired leading indices. Its front is the current maximum.

O(n) time; O(k) auxiliary space, excluding output.

Source file: [solution.py](solution.py).

## Important note

The accepted source contains two Solution definitions and harmless pass statements. Python uses the second class.

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
