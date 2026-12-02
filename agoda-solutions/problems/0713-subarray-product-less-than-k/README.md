# 713. Subarray Product Less Than K

[Question](question.md) | [Solution](solution.py)

## Approach

All values are positive integers. Extend a window by multiplying in the new
rightmost value, then remove leftmost values while its product is at least `k`.
Every suffix of the remaining window has product below `k`; add the window
length to count all valid subarrays ending here. For `k <= 1`, no nonempty
product qualifies, so return 0 immediately.

## DP state / transition

Not DP. Initialize `product = 1`, `left = 0`, `total = 0`.
For each `(right, value)`, set `product *= value`; while `product >= k`,
divide exactly with `product //= nums[left]` and increment `left`.
Then add `right-left+1` to `total`. If the current value alone is too large,
the window becomes empty and contributes 0.

## Dry run

From the question: `nums = [10,5,2,6]`, `k = 100`.
Initially `left = 0`, `product = 1`, `total = 0`.

| `right` / value | Product after multiplying | Shrink action | `left` after | Product after | Added suffixes | `total` |
|---|---:|---|---:|---:|---:|---:|
| 0 / 10 | 10 | None | 0 | 10 | 1 | 1 |
| 1 / 5 | 50 | None | 0 | 50 | 2 | 3 |
| 2 / 2 | 100 | Divide by `nums[0] = 10` | 1 | 10 | 2 | 5 |
| 3 / 6 | 60 | None | 1 | 60 | 3 | 8 |

Return `8`. At index 2 the valid window is `[5,2]`, whose product is
10 (not 5); at index 3 its suffixes are `[6]`, `[2,6]`, and `[5,2,6]`.

The question's `nums = [1000]`, `k = 2` exercises an empty window:

| Step | `left` | `product` | Added | `total` |
|---|---:|---:|---:|---:|
| Initialize | 0 | 1 | Not yet | 0 |
| Multiply at right 0 | 0 | 1000 | Not yet | 0 |
| Divide out 1000 | 1 | 1 | `0 - 1 + 1 = 0` | 0 |

Return `0`.

## Complexity

Time `O(n)` because each boundary advances at most `n` times; the nested
loop is amortized linear. Auxiliary space `O(1)`; no window slices or copies.
Under the constraints, the temporary product is bounded by the previous valid
product times at most 1000, so bounded-integer arithmetic suffices.

## Edge cases

- `k = 0` or `k = 1` returns 0 before scanning.
- For the question's `[1,1,1]`, `k = 2`, all six subarrays qualify.
- Product equal to `k` must be removed because the inequality is strict.
- Zero and negative values are excluded by constraints. Contrary to the source
  comment's suggestion, zero handling is not part of this algorithm's contract.
