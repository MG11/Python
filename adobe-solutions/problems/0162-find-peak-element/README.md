# 162. Find Peak Element

[Question](question.md) | [Solution](solution.py)

## Approach

Use **binary search** on the slope between `middle` and `middle+1`.
An upward slope guarantees a peak to the right; a downward slope guarantees
one at `middle` or to the left. The array need not have only one peak.

## State and updates

Maintain inclusive interval `[left,right]` containing a peak. While
`left < right`, compute floor midpoint. If `nums[middle] < nums[middle+1]`,
set `left=middle+1`; otherwise set `right=middle`.
When they meet, return `left`.

## Dry run

`nums=[2,5,3,7,4]`.

| left | right | middle | Comparison | Update |
|---|---|---|---|---|
| 0 | 4 | 2 | `3 < 7` | `left=3` |
| 3 | 4 | 3 | `7 > 4` | `right=3` |
| 3 | 3 | Stop | Index 3 is a peak | Return 3 |

## Why it works

On an upward slope, continuing right must eventually descend, producing a
peak, or reach the right endpoint, whose outside neighbor is negative infinity.
The symmetric argument applies to a downward slope on the left. Unequal
adjacent values rule out flat plateaus, preserving a strict peak after each
halving. Thus the remaining single index is a peak.

## Complexity and edge cases

`O(log n)` time, `O(1)` space. When the loop runs, `middle < right`,
so accessing `middle+1` is safe. A singleton immediately returns zero;
two-element and monotonic inputs work naturally. With multiple peaks,
tests validate the peak property rather than demanding one fixed answer.
A linear maximum scan is simpler but violates the required time bound.
