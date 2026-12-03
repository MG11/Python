# 849. Maximize Distance to Closest Person

[Question](question.md) | [Zero-run solution](solution.py) |
[Preserved accepted two-pass solution](solution_accepted.py)

## Approach

Scan every maximal consecutive run of empty seats. For a run between two
occupied seats, choose a middle seat: a run of length `k` gives distance
`(k + 1) // 2`. For a run at either end of the row, choose the outermost
seat: its best distance is `k`, because a person exists on only one side.

Choose the run with the greatest **achievable distance**, not necessarily
the longest run. For `[0,0,0,1,0,0,0,0,1]`, the leading run of 3 gives
distance 3, while the longer interior run of 4 gives only distance 2.
There is no need to actually write a `1`; return the best distance.

## State and updates

`i` scans the row and `best` stores the greatest candidate distance seen.
Skip occupied seats. At an empty seat, save `start=i` and advance `i` past
the entire zero-run, so `length=i-start`.
If `start == 0` or `i == n`, the run touches an endpoint and contributes
`length`; otherwise it contributes `(length+1)//2`.
Update `best` and continue. The input is not modified.

## Dry run

`seats=[0,0,0,1,0,0,0,0,1]`.

| Zero-run indices | Length | Type | Candidate distance | best |
|---|---|---|---|---|
| 0..2 | 3 | Leading | `3` | 3 |
| 4..7 | 4 | Between occupied indices 3 and 8 | `(4+1)//2 = 2` | 3 |

Return 3 by choosing index 0. Choosing the middle of the longer zero-run
would achieve only distance 2.

For `[1,0,0,0,0]`, the trailing run has length 4, so the answer is 4.

## Why it works

Every empty seat belongs to exactly one maximal zero-run.
Inside a bounded run, the closest occupied seats are its two neighbors,
and sitting in the middle maximizes the smaller of those distances.
Inside a boundary run, moving toward the outer end increases the distance
to the only relevant occupied neighbor. The algorithm evaluates the optimum
for every run, so their maximum is the optimum over all empty seats.

## Complexity and edge cases

`O(n)` time, `O(1)` auxiliary space. Although the code has nested loops,
`i` only moves forward, so each seat is examined a constant number of times.
No arrays or slices are allocated.

Leading and trailing runs, odd/even interior lengths, a single empty seat,
and only one occupied seat all follow the same rules. An all-empty or
all-occupied row is excluded by the contract.

## Accepted reference and provenance

The zero-run implementation was requested on December 3, 2026 and is locally
validated, not submitted. Your accepted two-pass implementation is preserved
unchanged in [solution_accepted.py](solution_accepted.py), with its original
`O(n)` auxiliary-space usage and browser-verified fingerprint.
It computes left/right distance arrays and maximizes their pointwise minimum.
See [question provenance](question.md) for its submission link.
