# https://leetcode.com/problems/subarray-sum-equals-k/
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        data = {0:1} # key stores sum, value stores number of times this sum occured
        counter = 0
        sum = 0
        for i in nums:
            sum += i
            if data.get(sum - k):
                counter += data[sum-k]
            if not data.get(sum):
                data[sum] = 1
            else:
                data[sum] += 1
        return counter

"""
## Problem

Count continuous subarrays whose sum is exactly `k`.

## Algorithm

Track the running prefix sum. Before updating the map, check whether
`sum - k` has appeared.

Why:

```text
prefix_sum[right] - prefix_sum[left] == k
```

is equivalent to:

```text
prefix_sum[left] == prefix_sum[right] - k
```

The map stores how many earlier prefix sums can start a valid subarray.

## Complexity

- Time: `O(n)`
- Space: `O(n)`

## Dry Run: `nums = [1, 1, 1]`, `k = 2`

Initial state: `data = {0: 1}`, `sum = 0`, `counter = 0`.

| Index | Running sum | Lookup `sum - k` | Count added | Prefix map |
|---:|---:|---:|---:|---|
| `0` | `1` | `-1` | `0` | `{0:1, 1:1}` |
| `1` | `2` | `0` | `1` | `{0:1, 1:1, 2:1}` |
| `2` | `3` | `1` | `1` | `{0:1, 1:1, 2:1, 3:1}` |

Valid subarrays are `[1, 1]` at indices `0-1` and `1-2`.

Final result: `counter = 2`.

## Example

For `[1, 1, 1]` and `k = 2`, the prefix-sum map finds three prefix pairs,
returning `2`.

## Edge Cases

- Negative numbers are supported.
- `[0, 0]`, `k = 0`, returns `2`.
- `{0: 1}` handles subarrays that start at index `0`.
"""

