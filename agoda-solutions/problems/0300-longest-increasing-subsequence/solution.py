class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [1]*n

        for i in range(n-1, -1, -1):
            for j in range(i, n):
                if nums[i] < nums[j]:
                    dp[i] = max(dp[i], 1 + dp[j])
        return max(dp)


# dp keep max value of max length till i
class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [1] * n

        for i in range(n):
            for j in range(i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], 1 + dp[j])

        return max(dp, default=0)
"""
## Problem

Find the length of the longest strictly increasing subsequence.

## Algorithm

This is bottom-up dynamic programming from right to left.
`dp[i]` is the longest increasing subsequence starting at index `i`.

For each `i`, inspect every later `j`. If `nums[j]` is larger than `nums[i]`,
then `1 + dp[j]` is a candidate subsequence starting at `i`.

## Example

For `[10, 9, 2, 5, 3, 7, 101, 18]`:

- `dp` computes lengths for subsequences starting at each position.
- The maximum becomes `4`: `[2, 3, 7, 18]`.

## Complexity

- Time: `O(n^2)`
- Space: `O(n)`

## Dry Run: `[10, 9, 2, 5, 3, 7, 101, 18]`

Scan from right to left, storing the LIS length starting at each index.

| Index | Value | Candidate state | `dp[index]` |
|---:|---:|---|---:|
| `7` | `18` | No larger later value | `1` |
| `6` | `101` | No larger later value | `1` |
| `5` | `7` | `7 -> 101` or `7 -> 18` | `2` |
| `3` | `5` | `5 -> 7 -> 18` | `3` |
| `2` | `2` | `2 -> 5 -> 7 -> 18` | `4` |
| Earlier | `10`, `9` | Better chains may start later | `1` |

Final result: `max(dp) = 4`.

## Edge Cases

- `[]` would make `max(dp)` invalid, although the problem disallows an empty input.
- `[1, 1, 1]` returns `1`.
- Descending input returns `1`.
"""

