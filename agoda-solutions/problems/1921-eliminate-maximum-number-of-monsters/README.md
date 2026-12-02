# 1921. Eliminate Maximum Number of Monsters

[Question](question.md) | [Solution](solution.py)

## Approach

Compute each monster's arrival time `dist[i] / speed[i]` and sort the times.
Shoot the earliest-arriving remaining monster at minutes `0, 1, 2, ...`.
This greedy order handles the most urgent deadline first. If the next
arrival is at or before the next shot, the city is already lost and no
different order could have eliminated more monsters.

## DP state / transition

This is not DP. The sorted list `time` contains arrival deadlines.
`counter` starts at `0`. For each index/shot minute `i`:

- If `time[i] > i`, increment `counter`.
- Otherwise, immediately return `counter`.

Return `counter` after all shots if none fails. The inequality is strict:
arrival exactly at a shot's minute loses before the shot.

## Dry run

Use the question example `dist = [1,3,4]`, `speed = [1,1,1]`.
Arrival times sort to `[1.0, 3.0, 4.0]`; initialize `counter = 0`.

| Shot minute `i` | Next arrival | Check | `counter` afterward |
|---|---|---|---|
| `0` | `1.0` | `1.0 > 0`: shoot | `1` |
| `1` | `3.0` | `3.0 > 1`: shoot | `2` |
| `2` | `4.0` | `4.0 > 2`: shoot | `3` |

Return `3`.

For the question's boundary example `dist = [1,2]`, `speed = [1,2]`,
sorted arrival times are `[1.0, 1.0]`:

| Shot minute `i` | Next arrival | Check | Result |
|---|---|---|---|
| `0` | `1.0` | `1.0 > 0` | `counter = 1` |
| `1` | `1.0` | `1.0 > 1` is false | Return `1` |

## Complexity

For `n` monsters, time is `O(n log n)` for sorting plus a linear scan.
Auxiliary space is `O(n)` for the arrival times and sorting workspace.

## Edge cases

- Multiple monsters may arrive at the same time; there is still only one shot
  per minute.
- `[3,2,4]` with speeds `[5,3,2]` returns `1` because a remaining monster
  reaches the city before minute `1`.
- A single monster can always be eliminated at minute `0` under the positive
  distance/speed constraints.
- The preserved implementation uses floating-point division. Integer
  deadlines `(dist - 1) // speed` are an alternative for generalized larger
  integer ranges, but are not used in this source.
