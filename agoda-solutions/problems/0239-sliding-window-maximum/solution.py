# from collections import deque
class Solution:
    def maxSlidingWindow(self, nums, k):
        # Write your code here
        pass

        l, r = 0, 0
        ans = []
        q = deque()

        while r < len(nums):
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)

            if l > q[0]:
                q.popleft()
            
            if (r -l + 1) >= k:
                ans.append(nums[q[0]])
                l += 1
            r += 1
        return ans

"""
## Problem

Return the maximum value in every contiguous window of size `k`.

## Algorithm

Maintain a monotonic decreasing deque containing possible maximum indices.

- Before appending a new right index, remove smaller values from the back.
- Remove indices that have moved outside the window.
- Once the window reaches size `k`, append `nums[q[0]]`.

The front of the deque is always the maximum of the current window.

## Complexity

- Time: `O(n)`
- Space: `O(k)`

## Dry Run: `nums = [1, 3, -1, -3, 5, 3, 6, 7]`, `k = 3`

| Right index | Deque indices before result | Window maximum |
|---:|---|---:|
| `0` | `[0]` | Not yet |
| `1` | Remove `0`; `[1]` | Not yet |
| `2` | `[1, 2]` | `3` |
| `3` | Remove expired or smaller entries | `3` |
| `4` | `[4]` | `5` |
| `5` | `[4, 5]` | `5` |
| `6` | `[6]` | `6` |
| `7` | `[7]` | `7` |

Final result: `[3, 3, 5, 5, 6, 7]`.

## Example

For `[1,3,-1,-3,5,3,6,7]` and `k = 3`, the result is
`[3,3,5,5,6,7]`.

## Edge Cases

- `k == 1` returns the original array.
- `k == n` returns `[max(nums)]`.
- An empty array returns `[]`.

Note: this file appears to contain the implementation twice. The explanation
applies to both copies.
"""

from collections import deque
class Solution:
    def maxSlidingWindow(self, nums, k):
        # Write your code here
        pass

        l, r = 0, 0
        ans = []
        q = deque()

        while r < len(nums):
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)

            if l > q[0]:
                q.popleft()
            
            if (r -l + 1) >= k:
                ans.append(nums[q[0]])
                l += 1
            r += 1
        return ans
