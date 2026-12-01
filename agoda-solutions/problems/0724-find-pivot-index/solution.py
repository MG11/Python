class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        total = sum(nums)
        left = 0
        for index, value in enumerate(nums):
            if left == total - left - value:
                return index
            left += value
        return -1

"""
## Problem

Find an index where the sum of elements on the left equals the sum on the right.

## Algorithm

First calculate `total`. Scan left to right while maintaining `left`:

- Right sum is `total - left - value`.
- If both sums are equal, return the current index.
- Otherwise, add the current value to `left`.

## Complexity

- Time: `O(n)`
- Space: `O(1)`

## Dry Run: `[1, 7, 3, 6, 5, 6]`

Initial state: `total = 28`, `left = 0`.

| Index | Value | Left sum | Right sum | Pivot? |
|---:|---:|---:|---:|---|
| `0` | `1` | `0` | `27` | No |
| `1` | `7` | `1` | `20` | No |
| `2` | `3` | `8` | `17` | No |
| `3` | `6` | `11` | `11` | Yes |

Final result: `3`.

## Example

For `[1, 7, 3, 6, 5, 6]`, index `3` has left sum `11` and right sum `11`.

## Edge Cases

- Pivot `0` requires no left elements.
- Pivot `n - 1` requires no right elements.
- No pivot returns `-1`.
"""
