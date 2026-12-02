# 295. Find Median from Data Stream

[Question](question.md) | [Preserved accepted source](solution.py) |
[Corrected variant](solution_fixed.py)

## Preserved-source issue and minimum correction

The browser verifies historical acceptance, **not universal correctness**.
The accepted source's insertion branch reads:

```python
elif self.minheap and self.maxheap[0] < num:
```

`maxheap[0]` is a negated value, so this is not a valid comparison with
the new logical value. The minimum behavioral correction is:

```python
elif self.minheap and self.minheap[0] < num:
```

`solution.py` remains unchanged. `solution_fixed.py` applies that one comparison
fix and adds its own `heapq` import, without changing the algorithm. It is
the locally validated correct variant, not another accepted submission.

For `[-8,-5,-4]`, after two insertions the logical lower half is `[-8]`
and upper is `[-5]`. Inserting `-4` takes neither conditional branch in the
accepted source because `8 < -4` is false. It enters the lower half, whose
new maximum `-4` exceeds upper's minimum `-5`. Sizes remain balanced but
ordering is broken, and the reported median is `-4` instead of `-5`.

## Approach

Partition the stream into a lower half (max-heap using negated numbers) and
an upper half (min-heap). Their boundary values are exactly the median
candidates; full sorting is unnecessary.

## State and updates

In the corrected variant, every lower value is at most every upper value.
`maxheap` (logical lower half) has either the same size as `minheap` or one
extra element. Put a value below the lower maximum
into `maxheap`, a value above the upper minimum into `minheap`, and an
in-between value into `maxheap`. If lower is two larger, move its maximum
up; if upper is larger, move its minimum down. `size` tracks the count.
Odd count returns lower's maximum; even count averages both heap roots.

## Dry run

Heaps below are displayed as sorted logical values, not internal heap arrays.

| Insert | Lower half | Upper half | Median |
|---|---|---|---|
| 8 | `[8]` | `[]` | 8.0 |
| 2 | `[2]` | `[8]` | 5.0 |
| -1 | `[-1,2]` | `[8]` | 2.0 |
| 5 | `[-1,2]` | `[5,8]` | 3.5 |

## Why it works

For the corrected variant, insertion chooses a half that preserves every
lower value being at most every upper value. Rebalancing moves only a boundary
element, so it preserves ordering while restoring the size invariant.
Their roots are therefore exactly the middle one or two values.
The preserved original does not always maintain the ordering invariant, as
the negative counterexample above demonstrates.

## Complexity, edge cases, and alternatives

Insertion `O(log n)`, median query `O(1)`, storage `O(n)`.
Negating numbers handles negatives and duplicates with the corrected comparison.
An empty query is excluded by LeetCode; these files do not promise a result
for it. The preserved source relies on judge-provided `heapq`, which the local
harness supplies without altering its contents.

A sorted list offers constant-time queries but linear-time insertion.
For all values in 0..100, 101 frequency buckets give `O(1)` updates and
`O(101)` rank queries. For 99% in that range, combine buckets with ordered
outlier storage: track outlier counts and select exact ranks in a tail when
necessary. Merely discarding the 1% is not correct, especially early on.
