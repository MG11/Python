class Solution:
    def findShortestSubArray(self, nums: list[int]) -> int:
        first = {}
        last = {}
        counts = {}
        for index, value in enumerate(nums):
            first.setdefault(value, index)
            last[value] = index
            counts[value] = counts.get(value, 0) + 1
        degree = max(counts.values())
        return min(last[value] - first[value] + 1
                   for value, count in counts.items() if count == degree)

"""
## Problem

Find the shortest contiguous subarray whose degree is the same as the full array.

## Algorithm

For each value, store:

- its first index,
- its last index,
- its frequency.

The array degree is the maximum frequency. For every value with that frequency,
calculate `last - first + 1` and return the minimum length.

## Complexity

- Time: `O(n)`
- Space: `O(n)`

## Dry Run: `[1, 2, 2, 3, 1]`

| Value | First index | Last index | Count |
|---:|---:|---:|---:|
| `1` | `0` | `4` | `2` |
| `2` | `1` | `2` | `2` |
| `3` | `3` | `3` | `1` |

The array degree is `2`. Both `1` and `2` have degree `2`.

| Value | Shortest span |
|---|---:|
| `1` | `4 - 0 + 1 = 5` |
| `2` | `2 - 1 + 1 = 2` |

Final result: `2`.

## Example

For `[1, 2, 2, 3, 1]`, the degree is `2`. Both `1` and `2` have degree `2`,
but `2` has the shorter span of `1`, so the result is `2`.

## Edge Cases

- `[1]` returns `1`.
- Multiple maximum-degree values require comparing all of their spans.
"""
