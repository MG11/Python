# 70. Climbing Stairs

[Question](question.md) | [Solution](solution.py)

## Approach

Every valid climb ends with either a one-step move from the preceding stair or
a two-step move from two stairs earlier. Add those two disjoint possibilities.
Keep only the previous two counts rather than an entire DP array.

## DP state / transition

Let `ways(k)` count climbs to stair `k`.

- `ways(1) = 1`, `ways(2) = 2`; the code returns these directly.
- For `k >= 3`, `ways(k) = ways(k-1) + ways(k-2)`.
- Initialize `secondLast = 1`, `Last = 2`, `current = 0`.
- Each iteration computes `current = secondLast + Last`, then assigns
  `secondLast = Last` and `Last = current`.
- At loop index `i`, the computed result is `ways(i + 3)`.
- There are `n - 2` iterations; return `current`.

The explicit `n == 0` branch returns zero, not the combinatorial empty-climb
count. Zero is outside this problem's constraints.

## Dry run

For `n = 3`, the early-return condition is false:

| Step | `secondLast` | `Last` | `current` | Meaning |
|---|---:|---:|---:|---|
| Initialize | 1 | 2 | 0 | Counts for stairs 1 and 2 |
| `i = 0`, calculate | 1 | 2 | `1 + 2 = 3` | Count for stair 3 |
| `i = 0`, shift | 2 | 3 | 3 | Retain counts for stairs 2 and 3 |
| Return | 2 | 3 | 3 | Loop complete; return `3` |

For the boundary example `n = 2`:

| Step | Condition | Result |
|---|---|---|
| Enter | `n == 2` is true | Return `2` immediately |
| Finish | No rolling variables or loop initialized | `2` |

## Complexity

Time is `O(n)` and auxiliary space is `O(1)`; the two base cases take constant
time. No sequence of all intermediate counts is allocated.
Counts fit in a fixed-size integer within `1 <= n <= 45`.

## Edge cases

- `n = 1` returns `1` directly.
- `n = 2` returns `2` directly.
- `n = 45` returns `1836311903`.
- The source-comment case `n = 0` returns `0`, but is not a valid input here.
- Negative values are excluded; the recurrence is specified only for
  positive stair counts.
