# 713. Subarray Product Less Than K

**Difficulty:** Medium. [Original problem](https://leetcode.com/problems/subarray-product-less-than-k/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Count nonempty contiguous subarrays whose product is strictly smaller than k.
Entry point: `numSubarrayProductLessThanK`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= len(nums) <= 30000; 1 <= nums[i] <= 1000; 0 <= k <= 1000000.

## Examples and edge cases

- Arguments `[[10, 5, 2, 6], 100]` -> `8`.
- Arguments `[[1, 2, 3], 0]` -> `0`.
- Arguments `[[1, 1, 1], 1]` -> `0`.
- Arguments `[[1, 1, 1], 2]` -> `6`.
- Arguments `[[1000], 2]` -> `0`.

## Primary solution

**Original implementation; Python3.**
Written for this collection after inspecting the live contract. Not submitted to LeetCode and not claimed as previously accepted.

Positive inputs make a sliding window valid: shrink while its product reaches k, then count every suffix ending at the current index. No product qualifies when k <= 1.

O(n) time; O(1) auxiliary space.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
