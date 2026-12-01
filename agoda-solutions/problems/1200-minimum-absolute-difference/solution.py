class Solution:
    def minimumAbsDifference(self, arr: List[int]) -> List[List[int]]:
        arr = sorted(arr)

        minimum = float('inf')

        for i in range(1, len(arr)):
            minimum = min(minimum, arr[i] - arr[i-1])
        
        output = []

        for i in range(1, len(arr)):
            if arr[i] - arr[i-1] == minimum:
                output.append([arr[i-1], arr[i]])
        return output

"""
## Problem

Return every pair of integers with the minimum absolute difference.

## Algorithm

1. Sort the array.
2. Scan adjacent pairs to find the minimum difference.
3. Scan again and return all adjacent pairs having that difference.

Adjacent values in a sorted array suffice because a pair with the minimum
difference must be adjacent.

## Complexity

- Time: `O(n log n)`
- Space: `O(n)` for the output and sorting

## Dry Run: `[4, 2, 1, 3]`

Sorted array: `[1, 2, 3, 4]`.

| Adjacent pair | Difference |
|---|---:|
| `[1, 2]` | `1` |
| `[2, 3]` | `1` |
| `[3, 4]` | `1` |

Minimum difference: `1`.

Final result: `[[1, 2], [2, 3], [3, 4]]`.

## Example

For `[4, 2, 1, 3]`, the minimum difference is `1`, and the result is
`[[1,2],[2,3],[3,4]]`.

## Edge Cases

- Duplicate values produce `[x, x]`.
- An array with fewer than two elements is not a valid problem case.
"""
