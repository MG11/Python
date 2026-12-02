# 1011. Capacity To Ship Packages Within D Days

[Question](question.md) | [Solution](solution.py)

## Approach

Binary-search the ship's capacity from `max(weights)` to `sum(weights)`.
For each candidate, greedily load packages in their original order. When
adding a package exceeds capacity, move that package to a new day.
This greedy pass uses the minimum possible number of days at that capacity.
A larger capacity never requires more days.

## DP state / transition

This is not DP. Search state consists of inclusive bounds `start`, `end`,
and the best feasible capacity `res`, initially infinity.
For each midpoint `k`, start with `day = 1`, `weightSum = 0`.

- Add each weight to `weightSum`.
- If `weightSum > k`, increment `day` and reset `weightSum` to the current
  package's weight; that package begins the next day.
- If `day > days`, set `start = k + 1`.
- Otherwise, record `res = min(res, k)` and set `end = k - 1`.

Return `res` after `start > end`. The total-weight upper bound is always
feasible, so a valid result is recorded for every allowed input.

## Dry run

Use the question example `weights = [1,2,3,4,5,6,7,8,9,10]`, `days = 5`.
Initialize `start = 10`, `end = 55`, `res = infinity`.
In the grouping column, `/` separates consecutive shipping days.

| Range before | Capacity `k` | Greedy groups | Required days | Update | `res` |
|---|---|---|---|---|---|
| `[10, 55]` | `32` | `[1,2,3,4,5,6,7] / [8,9,10]` | `2` | `end = 31` | `32` |
| `[10, 31]` | `20` | `[1,2,3,4,5] / [6,7] / [8,9] / [10]` | `4` | `end = 19` | `20` |
| `[10, 19]` | `14` | `[1,2,3,4] / [5,6] / [7] / [8] / [9] / [10]` | `6` | `start = 15` | `20` |
| `[15, 19]` | `17` | `[1,2,3,4,5] / [6,7] / [8,9] / [10]` | `4` | `end = 16` | `17` |
| `[15, 16]` | `15` | `[1,2,3,4,5] / [6,7] / [8] / [9] / [10]` | `5` | `end = 14` | `15` |

Now `start = 15 > end = 14`. Return `15`.
The table follows the actual midpoint sequence in the source.

## Complexity

Let `n = len(weights)` and `R = sum(weights) - max(weights) + 1`.
Time is `O(n * (1 + log R))`, bounded by `O(n log(sum(weights)))`.
Auxiliary space is `O(1)`; the day groupings above are explanatory, not stored.

## Edge cases

- `weights = [5,2,4]`, `days = 1` requires capacity `11`.
- The same weights with `days = 3` require capacity `5`.
- A day's load exactly equal to capacity does not start a new day.
- Packages cannot be reordered or split; enough total capacity alone does not
  establish feasibility.
