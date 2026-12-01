"""
traverse from left to right to get 0 to their position
traverse from right to left to get 2 to their position
"""
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        if(len(nums) < 2):
            return
        start = 0
        end = 0
            
        while( end < len(nums)):
            if nums[start] != 0:
                while(nums[end] != 0 and end < len(nums) -1):
                    end += 1
                if(nums[end] == 0):
                    nums[start], nums[end] = nums[end], nums[start]
            start += 1
            end += 1
            
        end = len(nums) - 1
        start = len(nums) - 1
        while(end >= 0):
            if nums[start] != 2:
                while(nums[end] != 2 and end > 0):
                    end -= 1
                if(nums[end] == 2):
                    nums[start], nums[end] = nums[end], nums[start]
            start -= 1
            end -= 1

"""
## Problem

Sort an array containing only `0`, `1`, and `2` in-place.

## Algorithm

The implementation performs two passes:

1. Move every `0` to the left by swapping.
2. Move every `2` to the right by swapping.

The unmodified middle becomes `1`s.

## Complexity

- Time: `O(n)` overall
- Space: `O(1)`

## Dry Run: `[2, 0, 2, 1, 1, 0]`

| Pass | Action | Array state |
|---|---|---|
| Initial | No swaps yet | `[2, 0, 2, 1, 1, 0]` |
| First left-to-right pass | Move the first `0` to the left | `[0, 2, 2, 1, 1, 0]` |
| Continue first pass | Move the next `0` left | `[0, 0, 2, 1, 1, 2]` |
| Right-to-left pass | Move `2`s to the right | `[0, 0, 1, 1, 2, 2]` |

Final result: `[0, 0, 1, 1, 2, 2]`.

## Example

`[2, 0, 2, 1, 1, 0]` becomes `[0, 0, 1, 1, 2, 2]`.

## Edge Cases

- Arrays of length `0` or `1` need no work.
- All equal values remain unchanged.
"""
            
