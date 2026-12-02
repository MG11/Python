# 300. Longest Increasing Subsequence

[Question](question.md) | [Solution](solution.py)

## Approach

The file has two `Solution` definitions. The effective, second class scans
left to right and computes the best strictly increasing subsequence ending at
each index. It checks every earlier index, so it does not implement the optional
`O(n log n)` follow-up.

The first, shadowed class instead scans right to left and computes lengths
starting at each index. The prose comment describes that earlier class, not the
class Python ultimately uses.

## DP state / transition

In the effective class, `dp[i]` is the maximum length ending at `i`.
Initialize every entry to 1, since each element alone is a subsequence.
For each `j < i` with `nums[j] < nums[i]`, update
`dp[i] = max(dp[i], 1 + dp[j])`. Return `max(dp, default=0)`.
The strict comparison prevents equal values from extending a subsequence.

## Dry run

From the question: `nums = [10,9,2,5,3,7,101,18]`.
Initially `dp = [1,1,1,1,1,1,1,1]`. Candidate lengths below include all
eligible earlier indices, in scan order.

| `i` / value | Eligible `j`: candidate length | `dp` after this outer iteration |
|---|---|---|
| 0 / 10 | None | `[1,1,1,1,1,1,1,1]` |
| 1 / 9 | None | `[1,1,1,1,1,1,1,1]` |
| 2 / 2 | None | `[1,1,1,1,1,1,1,1]` |
| 3 / 5 | 2: 2 | `[1,1,1,2,1,1,1,1]` |
| 4 / 3 | 2: 2 | `[1,1,1,2,2,1,1,1]` |
| 5 / 7 | 2: 2; 3: 3; 4: 3 | `[1,1,1,2,2,3,1,1]` |
| 6 / 101 | 0: 2; 1: 2; 2: 2; 3: 3; 4: 3; 5: 4 | `[1,1,1,2,2,3,4,1]` |
| 7 / 18 | 0: 2; 1: 2; 2: 2; 3: 3; 4: 3; 5: 4 | `[1,1,1,2,2,3,4,4]` |

Return `4`. For comparison, the shadowed starting-at-index DP would end as
`[2,2,4,3,3,2,1,1]`: the earlier 10 and 9 can each precede 101 or 18,
so their states are 2, not 1 as suggested in the source comment.

## Complexity

Time `O(n^2)` from all earlier-index comparisons, plus `O(n)` for the maximum.
Auxiliary space `O(n)` for `dp`. No slicing or subsequence copies are used.

## Edge cases

- The question's `[7,7,7]` returns 1 because equality never extends a chain.
- Strictly decreasing inputs likewise leave all states at 1.
- Negative values work with the same comparisons.
- Empty input is excluded; the effective class nevertheless returns 0, while
  the shadowed class would raise on `max([])`.
