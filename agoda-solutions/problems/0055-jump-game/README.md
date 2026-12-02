# 55. Jump Game

[Question](question.md) | [Solution](solution.py)

## Approach

Work backwards from the last index. If an earlier position can jump to or
beyond the current target, it becomes the new target: reaching it is enough
to finish through an already established path. The first index can finish
exactly when the target eventually moves to zero.

## DP state / transition

Not DP: backward greedy reachability with one target.

- Initialize `lastPosition = len(nums) - 1`.
- Iterate `i` from `len(nums) - 1` down through `1`; the tested position is
  `j = i - 1`, not `i`.
- If `nums[j] + j >= lastPosition`, assign `lastPosition = j`.
- Otherwise keep the target unchanged.
- Return `lastPosition == 0`.

No reachability array or recursive state is stored.

## Dry run

For `[2,3,1,1,4]`:

| Step / `i` | Tested `j` | Target before | Reach `j + nums[j]` | Target after |
|---|---:|---:|---:|---:|
| Initialize | - | - | - | 4 |
| 4 | 3 | 4 | `3 + 1 = 4` | 3 |
| 3 | 2 | 3 | `2 + 1 = 3` | 2 |
| 2 | 1 | 2 | `1 + 3 = 4` | 1 |
| 1 | 0 | 1 | `0 + 2 = 2` | 0 |
| Return | - | 0 | `0 == 0` | `true` |

For `[3,2,1,0,4]`, the initial target is also 4:

| `i` | Tested `j` | Reach | Target after |
|---:|---:|---:|---:|
| 4 | 3 | `3 + 0 = 3 < 4` | 4 |
| 3 | 2 | `2 + 1 = 3 < 4` | 4 |
| 2 | 1 | `1 + 2 = 3 < 4` | 4 |
| 1 | 0 | `0 + 3 = 3 < 4` | 4 |
| Return | - | Target never reaches 0 | `false` |

## Complexity

Time is `O(n)` with exactly `n - 1` checks for a nonempty array; auxiliary
space is `O(1)`. `range` does not materialize a copied array.

## Edge cases

- `[0]` is already at the destination, so the loop is empty and returns `true`.
- `[0,1]` cannot leave index zero and returns `false`.
- A zero can be bypassed if an earlier jump reaches beyond it; only reaching
  the target matters.
- Empty arrays and negative jump lengths are excluded by the constraints.
