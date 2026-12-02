# 295. Find Median from Data Stream

[Question](question.md) | [Solution](solution.py)

## Approach

Partition the stream into a lower half (max-heap using negated numbers) and
an upper half (min-heap). Their boundary values are exactly the median
candidates; full sorting is unnecessary.

## State and updates

Every lower value is at most every upper value. `lower` has either the same
size as `upper` or one extra element. On insertion, push the negated value
into `lower`, move lower's maximum into `upper`, and move upper's minimum
back if upper is larger. Odd count returns lower's maximum; even count
averages both heap roots.

## Dry run

Heaps below are displayed as sorted logical values, not internal heap arrays.

| Insert | Lower half | Upper half | Median |
|---|---|---|---|
| 8 | `[8]` | `[]` | 8.0 |
| 2 | `[2]` | `[8]` | 5.0 |
| -1 | `[-1,2]` | `[8]` | 2.0 |
| 5 | `[-1,2]` | `[5,8]` | 3.5 |

## Why it works

Moving lower's maximum to upper restores the ordering boundary after any
insertion. Moving upper's minimum back preserves that ordering while restoring
the size invariant. With sorted halves and balanced sizes, their roots are
the middle one or two values.

## Complexity, edge cases, and alternatives

Insertion `O(log n)`, median query `O(1)`, storage `O(n)`.
Negating numbers handles negatives and duplicates normally. An empty query
is excluded by LeetCode; locally it raises `ValueError` rather than returning
a misleading median.

A sorted list offers constant-time queries but linear-time insertion.
For all values in 0..100, 101 frequency buckets give `O(1)` updates and
`O(101)` rank queries. For 99% in that range, combine buckets with ordered
outlier storage: track outlier counts and select exact ranks in a tail when
necessary. Merely discarding the 1% is not correct, especially early on.
