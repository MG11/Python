# 239. Sliding Window Maximum

[Question](question.md) | [Solution](solution.py)

## Approach

Maintain a deque of possible maximum indices in nonincreasing value order.
Before appending `r`, remove strictly smaller trailing values. Then remove the
front if it is left of `l`. When the window reaches size `k`, record the front's
value and advance `l`; advance `r` on every iteration.

The file defines `Solution` twice; Python uses the second definition. Both
implementations match, and their `pass` statements do not skip any work.

## DP state / transition

Not DP. State is left/right boundaries `l, r`, candidate deque `q`, and output
`ans`. Each index enters once and leaves at most once. Equal candidates remain
in the deque because the comparison is `<`, not `<=`. The front represents the
maximum after expired candidates are removed.

## Dry run

From the question: `nums = [1,3,-1,-3,5,3,6,7]`, `k = 3`.
Initially `l = r = 0`, `q = []`, `ans = []`. The deque column is after
insertion and expiry, before recording a result.

| `r` / value | `l` before | Removed indices | `q` | Appended maximum | `l` after |
|---|---:|---|---|---|---:|
| 0 / 1 | 0 | None | `[0]` | Not full | 0 |
| 1 / 3 | 0 | 0 (smaller) | `[1]` | Not full | 0 |
| 2 / -1 | 0 | None | `[1,2]` | 3 | 1 |
| 3 / -3 | 1 | None | `[1,2,3]` | 3 | 2 |
| 4 / 5 | 2 | 3, 2, 1 (smaller) | `[4]` | 5 | 3 |
| 5 / 3 | 3 | None | `[4,5]` | 5 | 4 |
| 6 / 6 | 4 | 5, 4 (smaller) | `[6]` | 6 | 5 |
| 7 / 7 | 5 | 6 (smaller) | `[7]` | 7 | 6 |

Return `[3,3,5,5,6,7]`. For the question's `[2,2,2]`, `k = 2`,
the deque becomes `[0]`, `[0,1]`, then `[1,2]`: index 0 expires on
the last iteration, and the result is `[2,2]`.

## Complexity

Time `O(n)` amortized. Auxiliary space `O(k)` (temporarily up to `k+1`
candidates before expiry); output space `O(n-k+1)`. No window slices or copies.

## Edge cases

- `k = 1` produces each value in a new output list, not the original list.
- `k = n` gives one maximum; the question's negative-only example gives `[-2]`.
- Equal values are retained until expiry and still give correct maxima.
- Empty input and invalid window sizes are excluded by the constraints.
