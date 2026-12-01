# 15. 3Sum

**Difficulty:** Medium. [Original problem](https://leetcode.com/problems/3sum/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Return every distinct value triplet totaling zero, using three different array positions. Triplet order and result order are irrelevant.
Entry point: `threeSum`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

3 <= len(nums) <= 3000; -100000 <= nums[i] <= 100000.

## Examples and edge cases

- Arguments `[[-1, 0, 1, 2, -1, -4]]` -> `[[-1, -1, 2], [-1, 0, 1]]`.
- Arguments `[[0, 0, 0, 0]]` -> `[[0, 0, 0]]`.
- Arguments `[[0, 1, 1]]` -> `[]`.

## Primary solution

**User accepted; Python3.**
[Accepted submission](https://leetcode.com/problems/3sum/submissions/2168116184/), displayed date/time `2026-10-10 17:31` (page timezone unspecified); Chrome confirmed **316/316 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

Sort a copy, fix one distinct first value, and scan remaining pairs with two pointers. Skip duplicate pair values after a match.

O(n^2) time; O(n) auxiliary space for the sorted copy, excluding output.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
