# 560. Subarray Sum Equals K

**Difficulty:** Medium. [Original problem](https://leetcode.com/problems/subarray-sum-equals-k/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Count nonempty contiguous subarrays whose sum equals k; values may be negative or zero.
Entry point: `subarraySum`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= len(nums) <= 20000; values in [-1000,1000]; k in [-10000000,10000000].

## Examples and edge cases

- Arguments `[[1, 1, 1], 2]` -> `2`.
- Arguments `[[1, 2, 3], 3]` -> `2`.
- Arguments `[[0, 0, 0], 0]` -> `6`.
- Arguments `[[1, -1, 0], 0]` -> `3`.

## Primary solution

**User accepted; Python3.**
[Accepted submission](https://leetcode.com/problems/subarray-sum-equals-k/submissions/617122396/), displayed date/time `2022-01-11 00:41` (page timezone unspecified); Chrome confirmed **89/89 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

Count prior prefix sums equal to currentSum-k before recording the current prefix. Initialize the empty prefix with frequency one.

O(n) expected time; O(n) auxiliary space.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
