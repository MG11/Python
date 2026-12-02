# 724. Find Pivot Index

[Question](question.md) | [Solution](solution.py)

## Approach

Compute the total sum, then scan left to right with the sum strictly to the
left. At the current value, the strictly-right sum is
`total - left - value`. Return immediately on equality to obtain the leftmost
pivot. Otherwise include the current value in `left` before moving on.

## DP state / transition

Not DP. `total = sum(nums)` remains fixed and `left` starts at 0.
Before each comparison, `left` is the sum of indices before `index`.
If `left == total-left-value`, return `index`; otherwise update
`left += value`. If no comparison succeeds, return `-1`.

## Dry run

From the question: `nums = [1,7,3,6,5,6]`.
Initialization computes `total = 28`, `left = 0`.

| Index / value | `left` before | Right sum `28-left-value` | Equal? | Next action |
|---|---:|---:|---|---|
| 0 / 1 | 0 | 27 | No | `left = 1` |
| 1 / 7 | 1 | 20 | No | `left = 8` |
| 2 / 3 | 8 | 17 | No | `left = 11` |
| 3 / 6 | 11 | 11 | Yes | Return 3; do not update `left` |

Indices 4 and 5 are not visited in the second pass. Final result: `3`.

For the question's `nums = [1,2,3]`, initialize `total = 6`, `left = 0`:

| Index / value | Left sum | Right sum | `left` after failure |
|---|---:|---:|---:|
| 0 / 1 | 0 | 5 | 1 |
| 1 / 2 | 1 | 3 | 3 |
| 2 / 3 | 3 | 0 | 6 |

The loop finishes without equality; return `-1`.

## Complexity

Time `O(n)`: the initial sum always scans all elements, even if a pivot is
found immediately afterward. Auxiliary space `O(1)`; no prefix arrays, slices,
or copies are allocated.

## Edge cases

- Missing elements on either side contribute zero.
- The question's `[2,1,-1]` returns 0 because its right side sums to zero.
- `[0,0,0]` returns 0, not a later pivot.
- A single-element array has pivot 0.
- Negative values are valid; no monotonicity assumption is made.
- Empty input is excluded by constraints.
