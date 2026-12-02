# 15. 3Sum

[Question](question.md) | [Solution](solution.py)

## Approach

Sort a copy of the input. For each distinct fixed value, scan its suffix with
two pointers. A negative total needs a larger left value; a positive total
needs a smaller right value. After a match, move both pointers and skip their
duplicate values so each value triplet is emitted once.

The outer loop visits all indices, including the last two; those helper calls
simply have no valid pair. There is no positive-value early exit.

## DP state / transition

Not DP: sorted two-pointer search.

- Start with `ans = []` and `nums = sorted(nums)`.
- For each `i`, skip it if its value equals the previous fixed value.
- In `twoSum`, set `first = nums[i]`, `start = i + 1`, `end = n - 1`.
- While `start < end`, calculate `total = first + nums[start] + nums[end]`.
- If negative, increment `start`; if positive, decrement `end`.
- If zero, append the triplet, increment `start`, decrement `end`, then
  skip repeated values at both pointers while `start < end`.

Distinct pointer indices ensure three different positions are used.

## Dry run

Input `[-1, 0, 1, 2, -1, -4]`; sorted copy is `[-4, -1, -1, 0, 1, 2]`.
Initialize `ans = []`. Pointer columns show values before each check.

| `i` / fixed | `start` | `end` | Total | Action / next state |
|---|---:|---:|---:|---|
| 0 / -4 | 1 | 5 | -3 | `start = 2` |
| 0 / -4 | 2 | 5 | -3 | `start = 3` |
| 0 / -4 | 3 | 5 | -2 | `start = 4` |
| 0 / -4 | 4 | 5 | -1 | `start = 5`; helper ends |
| 1 / -1 | 2 | 5 | 0 | Append `[-1,-1,2]`; pointers become 3, 4 |
| 1 / -1 | 3 | 4 | 0 | Append `[-1,0,1]`; pointers become 4, 3; end |
| 2 / -1 | - | - | - | Duplicate fixed value; skip |
| 3 / 0 | 4 | 5 | 3 | `end = 4`; helper ends |
| 4 / 1 | 5 | 5 | - | No pair |
| 5 / 2 | 6 | 5 | - | No pair |
| Return | - | - | - | `[[-1,-1,2],[-1,0,1]]` |

For `[0,0,0,0]`, the first match uses indices 0, 1, 3; moving pointers
gives 2, 2, so the helper stops. All later fixed values are duplicates.
The result is `[[0,0,0]]`.

## Complexity

Time is `O(n^2)`, including `O(n log n)` sorting. Auxiliary space is `O(n)`
for the sorted copy and sorting workspace, not `O(1)` as an existing source
comment suggests. With `t` returned triplets, output takes `O(t)` space
(`t = O(n^2)`).

## Edge cases

- `[0,1,1]` returns `[]`; no pair reaches zero.
- `[0,0,0,0]` returns a single triplet despite repeated positions/values.
- The caller's input is not modified because `sorted` creates a new list.
- The source-comment examples `[]` and `[0]` return `[]`, but both are
  outside the constraint `len(nums) >= 3`.
