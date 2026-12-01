from bisect import bisect_left, bisect_right


class Solution:
    def maximumTeamSize(self, startTime: list[int], endTime: list[int]) -> int:
        starts = sorted(startTime)
        ends = sorted(endTime)
        return max(bisect_right(starts, end) - bisect_left(ends, start)
                   for start, end in zip(startTime, endTime))

"""
## Problem

Find the maximum number of intervals that overlap an interval in an array,
where interval overlap is inclusive.

## Algorithm

Sort separate copies of all start and end times.

For every interval `[start, end]`:

- Count starts `<= end` with `bisect_right`.
- Count ends `< start` with `bisect_left`.
- Their difference is the number of intervals overlapping this interval.

The maximum difference is the answer.

## Complexity

- Time: `O(n log n)`
- Space: `O(n)`

## Dry Run: `startTime = [1, 2, 3]`, `endTime = [4, 5, 6]`

Sorted starts: `[1, 2, 3]`; sorted ends: `[4, 5, 6]`.

| Interval | Starts `<= end` | Ends `< start` | Overlap count |
|---|---:|---:|---:|
| `[1, 4]` | `3` | `0` | `3` |
| `[2, 5]` | `3` | `0` | `3` |
| `[3, 6]` | `3` | `0` | `3` |

For each interval, no interval ends before it starts because all intervals
overlap in the middle of this example.

Final result: `3`.

## Edge Cases

- A point interval `[x, x]` includes other intervals that contain `x`.
- Zero-length intervals follow inclusive overlap semantics.
"""
