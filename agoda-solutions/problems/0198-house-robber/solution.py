class Solution:
    def robHelper(self, nums, dp, start):
        if (start >= len(nums)):
            return 0
        if dp[start] != -1:
            return dp[start]

        max1 = nums[start] + self.robHelper(nums, dp, start + 2)
        # ex: [4, 1, 1, 4]
        max2 = max(self.robHelper(nums, dp, start + 1), self.robHelper(nums, dp, start + 2))
        dp[start] = max(max1, max2)
        return dp[start]


    def rob(self, nums: List[int]) -> int:
        dp = [-1]*len(nums)  # (-1 to indicate dp is not filled )
        return self.robHelper(nums, dp, 0)

"""
## Problem

Choose the maximum sum of non-adjacent houses.

## Algorithm

Use memoized recursion. From each house `start`, there are two useful choices:

- Rob the current house and recurse to `start + 2`.
- Skip the current house and recurse to `start + 1`.

`dp[start]` stores the best result from this position so that repeated states
are calculated only once.

## Complexity

- Time: `O(n)`
- Space: `O(n)` for recursion and memoization

## Dry Run: `[1, 2, 3, 1]`

| Start index | Rob current? | Skip current? | Best |
|---:|---:|---:|---:|
| `3` | `1 + 0 = 1` | `0` | `1` |
| `2` | `3 + dp[4] = 3` | `dp[3] = 1` | `3` |
| `1` | `2 + dp[3] = 3` | `dp[2] = 3` | `3` |
| `0` | `1 + dp[2] = 4` | `dp[1] = 3` | `4` |

Final result: `4`, using houses `0` and `2`.

## Edge Cases

- `[]` returns `0`.
- `[1]` returns `1`.
- `[4, 1, 1, 4]` returns `8`.
"""

        
