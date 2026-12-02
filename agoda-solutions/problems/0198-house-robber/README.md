# 198. House Robber

[Question](question.md) | [Solution](solution.py)

## Approach

For each suffix, compare taking its first house (which forces skipping the next)
with skipping it. Memoize suffix results so shared recursive subproblems are
computed only once.

## DP state / transition

- `dp[start]` is the largest sum obtainable from indices `start` onward.
- Initialize every entry to `-1`, an uncomputed marker valid because amounts
  and optimal totals are nonnegative.
- If `start >= len(nums)`, return `0` before any array access.
- If `dp[start] != -1`, return the cached value.
- Evaluate the take branch first:
  `max1 = nums[start] + robHelper(nums, dp, start + 2)`.
- Then evaluate skip:
  `max2 = robHelper(nums, dp, start + 1)`.
- Save and return `dp[start] = max(max1, max2)`.
- `rob` returns the suffix result for index zero.

Out-of-range suffixes return zero directly; there are no allocated `dp[n]`
or `dp[n+1]` entries.

## Dry run

For `[1,2,3,1]`, initialize `dp = [-1,-1,-1,-1]`.
The take-first recursion descends from index 0 to 2; computations finish
in the order below.

| Event | Take value | Skip value | Memo after / return |
|---|---|---|---|
| Initialize; enter 0, then 2 | Pending | Pending | `[-1,-1,-1,-1]` |
| Index 4 from index 2 | Out of range | - | Return 0; memo unchanged |
| Index 3, called while skipping 2 | `1 + helper(5) = 1` | `helper(4) = 0` | `[-1,-1,-1,1]`; return 1 |
| Finish index 2 | `3 + 0 = 3` | `helper(3) = 1` | `[-1,-1,3,1]`; return 3 |
| Resume index 0 | `1 + 3 = 4` | Now enter index 1 | `[-1,-1,3,1]` |
| Index 1 | `2 + cached dp[3] = 3` | `cached dp[2] = 3` | `[-1,3,3,1]`; return 3 |
| Finish index 0 | 4 | 3 | `[4,3,3,1]`; return 4 |

Result: `4`, choosing indices 0 and 2. Calls at 4 and 5 are base cases,
not accesses to nonexistent memo entries.

## Complexity

Time is `O(n)`: each suffix is computed once with constant work and at most
two recursive calls. Auxiliary space is `O(n)` for the memo and recursive
stack. Recursion passes the same input and memo references; no suffix slices
or copies are created.

## Edge cases

- `[0]` returns `0`, which is a computed result distinct from sentinel `-1`.
- `[4,1,1,4]` returns `8`; both endpoints can be chosen.
- `[2,7,9,3,1]` returns `12`.
- The source-comment case `[]` returns `0` through the base case, but is
  excluded by `len(nums) >= 1`.
- Negative amounts are outside the constraints used to justify the sentinel.
