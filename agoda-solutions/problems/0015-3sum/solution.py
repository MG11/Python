class Solution:

    def twoSum(self, i, nums, ans):
        first = nums[i]
        start = i + 1
        end = len(nums) - 1

        while start < end:
            total = first + nums[start] + nums[end]

            if total == 0:
                ans.append([first, nums[start], nums[end]])
                start += 1
                end -= 1
                while start < end and nums[start] == nums[start - 1]:
                    start += 1
                while start < end and nums[end] == nums[end + 1]:
                    end -= 1
            elif total > 0:
                end -= 1
            else:
                start += 1

    def threeSum(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        ans = []
        nums = sorted(nums)
        for i in range(n):
            if i == 0 or nums[i - 1] != nums[i]:
                self.twoSum(i, nums, ans)
        return ans

"""
## Problem

Find all unique triplets whose values sum to zero.

## Algorithm

Sort the array, fix one value with `i`, and use two pointers (`start`, `end`)
for the remaining pair.

- If the sum is negative, increase `start`.
- If the sum is positive, decrease `end`.
- If the sum is zero, store the triplet and skip duplicate `start` and `end`
  values.

The outer loop also skips duplicate fixed values.

## Complexity

- Time: `O(n^2)` after sorting
- Space: `O(1)` auxiliary space, excluding the answer

## Dry Run: `[-1, 0, 1, 2, -1, -4]`

After sorting: `[-4, -1, -1, 0, 1, 2]`.

| Fixed value `nums[i]` | Two-pointer pair(s) | Result |
|---|---|---|
| `-4` | `-4 + 1 + 2 = -1`, then pointers close | No triplet |
| `-1` | `-1 + -1 + 2 = 0` | Add `[-1, -1, 2]` |
| `-1` | Duplicate fixed value is skipped | No duplicate |
| `0` | `0 + -1 + 1 = 0` | Add `[-1, 0, 1]` |
| Remaining values | No additional unique sums | Stop |

Final result: `[[-1, -1, 2], [-1, 0, 1]]`.

## Edge Cases

- `[]` and `[0]` return `[]`.
- Duplicate triplets are removed.
- `[0, 0, 0]` returns `[[0, 0, 0]]`.
"""

