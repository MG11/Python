class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        if k <= 1:
            return 0
        product = 1
        left = 0
        total = 0
        for right, value in enumerate(nums):
            product *= value
            while product >= k:
                product //= nums[left]
                left += 1
            total += right - left + 1
        return total

"""
## Problem

Count continuous subarrays whose product is strictly less than `k`.

## Algorithm

Use a sliding window. As `right` extends the window, multiply in the new value.
While the product is too large, remove values from the left using integer
division.

For each right endpoint, the number of valid subarrays ending here is
`right - left + 1`.

## Complexity

- Time: `O(n)` because each index enters and leaves the window once
- Space: `O(1)`

## Dry Run: `nums = [10, 5, 2, 6]`, `k = 100`

| Right | Value | Window action | Valid subarrays ending here |
|---:|---:|---|---:|
| `0` | `10` | Start window | `1` |
| `1` | `5` | Product `10 * 5 = 50` | `2` |
| `2` | `2` | Product `100`, reduce left to `5` | `2` |
| `3` | `6` | Product `60`, add it | `3` |

The valid subarrays are: `[10]`, `[5]`, `[2]`, `[6]`, `[10,5]`, `[5,2]`, `[2,6]`, `[5,2,6]`.

Final result: `8`.

## Edge Cases

- `k <= 1` returns `0`.
- Negative values are not allowed by the problem.
- A zero makes every window containing it valid until it is removed.
"""
