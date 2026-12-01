class Solution:
    def arrayRankTransform(self, arr: list[int]) -> list[int]:
        ranks = {value: rank for rank, value in enumerate(sorted(set(arr)), 1)}
        return [ranks[value] for value in arr]

"""
## Problem

Replace every array value with its rank among unique values.

## Algorithm

Sort the unique values and assign ranks starting at `1`.
Then map every original value through this rank dictionary.

## Complexity

- Time: `O(n log n)`
- Space: `O(n)`

## Dry Run: `[40, 10, 20, 30]`

Sorted unique values:

| Unique value | Rank |
|---:|---:|
| `10` | `1` |
| `20` | `2` |
| `30` | `3` |
| `40` | `4` |

| Original value | Mapped rank |
|---:|---:|
| `40` | `4` |
| `10` | `1` |
| `20` | `2` |
| `30` | `3` |

Final result: `[4, 1, 2, 3]`.

## Example

`[40, 10, 20, 30]` becomes `[4, 1, 2, 3]`.

## Edge Cases

- Duplicate values receive the same rank.
- `[]` returns `[]`.
"""
