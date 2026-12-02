# 3893. Maximum Team Size with Overlapping Intervals

[Question](question.md) | [Solution](solution.py)

## Approach

Try each employee's closed interval `[start, end]` as the team's center.
Every other member must overlap this interval, but teammates need not
overlap one another or share a common instant.

Sort separate copies of all starts and all ends. For each center, subtract
the intervals ending before `start` from the intervals starting by `end`.
The difference counts every interval overlapping the center, including itself.
Return the largest such count.

## DP state / transition

This is not DP. The sorted `starts` and `ends` lists support two binary
searches for each original interval:

```text
started = bisect_right(starts, end)    # number of starts <= end
finished = bisect_left(ends, start)   # number of ends < start
overlaps = started - finished
answer = maximum overlaps across all candidate centers
```

Every interval counted by `finished` is also in `started` because each valid
interval has `its_start <= its_end < start <= end`.
The asymmetric binary searches preserve inclusive endpoint overlap.

## Dry run

Use the question example `startTime = [3,4,6]`, `endTime = [8,5,7]`.
Sorted arrays are `starts = [3,4,6]`, `ends = [5,7,8]`.

| Candidate center | Starts `<= end` | Ends `< start` | Overlaps, including itself | Best so far |
|---|---|---|---|---|
| `[3,8]` | `3` | `0` | `3` | `3` |
| `[4,5]` | `2` | `0` | `2` | `3` |
| `[6,7]` | `3` | `1` | `2` | `3` |

Return `3`. The intervals `[4,5]` and `[6,7]` do not overlap each other,
but both overlap the center `[3,8]`, so all three employees form a valid team.
The best-so-far column explains the source's `max(...)` reduction.

## Complexity

For `n` intervals, sorting and the two binary searches per interval take
`O(n log n)` total time. Auxiliary space is `O(n)` for sorted endpoint copies;
the candidate counts are generated lazily.

## Edge cases

- `startTime = [1,2]`, `endTime = [2,3]` returns `2`: sharing time `2`
  counts as overlap.
- Disjoint intervals `[2,3]`, `[5,7]`, `[8,9]` give team size `1`.
- The single point interval `[0,0]` gives `1`.
- An empty interval list is outside the constraints; at least one candidate
  center is guaranteed.
