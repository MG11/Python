# 1200. Minimum Absolute Difference

[Question](question.md) | [Solution](solution.py)

## Approach

Sort a copy of the distinct values. A minimum-difference pair must be adjacent
in sorted order: a value between two nonadjacent endpoints gives a smaller
gap. Scan once to find the minimum adjacent gap, then scan again to collect
every adjacent pair with that gap. Sorted traversal gives the required output
order.

## DP state / transition

This is not DP. In the first pass, `minimum` starts at infinity:

```text
minimum = min(minimum, arr[i] - arr[i - 1])
```

In the second pass, `output` starts empty. Append `[arr[i - 1], arr[i]]`
whenever its difference equals `minimum`. `arr = sorted(arr)` creates a new
list, so the caller's input is not modified.

## Dry run

Use the question example `arr = [4, 2, 1, 3]`.
After sorting, `arr = [1, 2, 3, 4]`.

| First-pass `i` | Adjacent pair | Difference | `minimum` afterward |
|---|---|---|---|
| Initial | None | None | Infinity |
| `1` | `[1, 2]` | `1` | `1` |
| `2` | `[2, 3]` | `1` | `1` |
| `3` | `[3, 4]` | `1` | `1` |

| Second-pass `i` | Difference equals `1`? | `output` afterward |
|---|---|---|
| Initial | Not checked | `[]` |
| `1` | Yes | `[[1, 2]]` |
| `2` | Yes | `[[1, 2], [2, 3]]` |
| `3` | Yes | `[[1, 2], [2, 3], [3, 4]]` |

Return `[[1, 2], [2, 3], [3, 4]]`.

## Complexity

For `n` values and `p` returned pairs, time is `O(n log n)` for sorting plus
two linear scans. Auxiliary space is `O(n)` for the sorted copy and sorting
workspace, excluding the `O(p)` output, where `p <= n - 1`.

## Edge cases

- `[1,3,6,10,15]` has only one minimum pair, `[1,3]`.
- `[-4,-1,2]` has tied minimum gaps and returns both adjacent pairs.
- Negative values work because sorted adjacent subtraction is nonnegative.
- Inputs contain at least two distinct values; duplicate values and arrays
  shorter than two are outside the question's constraints.
