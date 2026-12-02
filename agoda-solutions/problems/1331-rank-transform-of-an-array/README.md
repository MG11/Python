# 1331. Rank Transform of an Array

[Question](question.md) | [Solution](solution.py)

## Approach

Deduplicate the values, sort them, and assign consecutive ranks starting at
`1`. Then look up each original element's rank without reordering the input.
Equal values share a dictionary entry and therefore receive equal ranks.

## DP state / transition

This is not DP. `ranks` maps each distinct value to its one-based position in
`sorted(set(arr))`. The second list comprehension applies
`result[i] = ranks[arr[i]]`. No recurrence or previous result is needed.

## Dry run

Use the question example `arr = [40, 10, 20, 30]`.
Sorted unique values are `[10, 20, 30, 40]`.

| Value in sorted order | Assigned rank | `ranks` after assignment |
|---|---|---|
| `10` | `1` | `{10: 1}` |
| `20` | `2` | `{10: 1, 20: 2}` |
| `30` | `3` | `{10: 1, 20: 2, 30: 3}` |
| `40` | `4` | `{10: 1, 20: 2, 30: 3, 40: 4}` |

| Original index | Original value | Looked-up rank | Output prefix |
|---|---|---|---|
| `0` | `40` | `4` | `[4]` |
| `1` | `10` | `1` | `[4, 1]` |
| `2` | `20` | `2` | `[4, 1, 2]` |
| `3` | `30` | `3` | `[4, 1, 2, 3]` |

Return `[4, 1, 2, 3]`. The original array is unchanged.

## Complexity

For `n` elements and `U` distinct values, expected time is
`O(n + U log U)`, including set/dictionary operations and sorting.
Auxiliary space is `O(U)`, excluding the `O(n)` returned list.

## Edge cases

- `[]` returns `[]`; empty input is allowed.
- `[100,100,100]` returns `[1,1,1]`.
- `[-10,0,-10]` returns `[1,2,1]`; ranks depend on ordering, not magnitude.
- Ranks have no gaps even if the original values do.
