# 162. Find Peak Element

[Question](question.md) | [Solution](solution.py)

## Approach

Use **binary search** on the slope between `middle` and `middle+1`.
An upward slope guarantees a peak to the right; a downward slope guarantees
one at `middle` or to the left. The array need not have only one peak.

## State and updates

The accepted source maintains inclusive interval `[start,end]` containing a
peak. While at least three candidates remain (`start+1 < end`), compute `mid`.
Return it immediately if it beats both neighbors. Otherwise, an upward
right slope sets `start=mid+1`; if not, set `end=mid-1`.
With one or two candidates left, return the larger endpoint's index.

## Dry run

`nums=[2,5,3,7,4]`.

| start | end | mid | Comparison | Update |
|---|---|---|---|---|
| 0 | 4 | 2 | Not a peak; `7 > 3` | `start=3` |
| 3 | 4 | Stop | `7 >= 4` | Return start, index 3 |

## Why it works

An interior midpoint that beats both neighbors is already a peak. Otherwise,
following an upward slope must eventually descend or reach an endpoint,
so that direction contains a peak. If the midpoint is not a peak and its
right neighbor is smaller, its left neighbor must be larger; discarding
the midpoint and right half is safe. Boundary slopes established by each
update ensure the larger of the last one/two candidates is also a peak in
the original array.

## Complexity and edge cases

`O(log n)` time, `O(1)` space. When the loop runs, `start < mid < end`,
so accessing both neighbors is safe. A singleton immediately returns zero;
two-element and monotonic inputs work naturally. With multiple peaks,
tests validate the peak property rather than demanding one fixed answer.
A linear maximum scan is simpler but violates the required time bound.
