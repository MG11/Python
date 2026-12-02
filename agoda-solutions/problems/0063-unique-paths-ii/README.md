# 63. Unique Paths II

[Question](question.md) | [Solution](solution.py)

## Approach

Process cells in row-major order, counting paths from above and from the left.
Obstacles have zero paths. Although the problem is a two-dimensional grid DP,
the implementation stores only one row, updating it in place.

The preserved code prints the initialized DP list once before processing cells.
That debug output is separate from the returned answer.

## DP state / transition

Let `R` and `C` be the row and column counts.

- Allocate `dp = [0] * (C + 1)`; `dp[0]` is a permanent zero left boundary.
- Set `dp[1] = 1` if the start is open, otherwise zero. This seeds one path
  into the start; processing it adds the zero sentinel, so it is not doubled.
- Before updating `(r,c)`, `dp[c+1]` is the count from above and `dp[c]`
  is the already-updated count from the left.
- Open cell: `dp[c+1] += dp[c]`.
- Obstacle: `dp[c+1] = 0`, discarding any paths from above.
- Return `dp[C]`.

Conceptually, `ways[r][c] = ways[r-1][c] + ways[r][c-1]` on free cells,
with zero outside the grid and on obstacles, and an open start seeded to one.

## Dry run

For `[[0,0,0],[0,1,0],[0,0,0]]`, initialization and the printed list are
`[0,1,0,0]`.

| Cell | Above / existing slot | Left | Update | Full `dp` after |
|---|---:|---:|---|---|
| Initialize | - | - | Seed start | `[0,1,0,0]` |
| (0,0) | 1 (seed) | 0 | `1 + 0` | `[0,1,0,0]` |
| (0,1) | 0 | 1 | `0 + 1` | `[0,1,1,0]` |
| (0,2) | 0 | 1 | `0 + 1` | `[0,1,1,1]` |
| (1,0) | 1 | 0 | `1 + 0` | `[0,1,1,1]` |
| (1,1) | 1 | 1 | Obstacle: reset to 0 | `[0,1,0,1]` |
| (1,2) | 1 | 0 | `1 + 0` | `[0,1,0,1]` |
| (2,0) | 1 | 0 | `1 + 0` | `[0,1,0,1]` |
| (2,1) | 0 | 1 | `0 + 1` | `[0,1,1,1]` |
| (2,2) | 1 | 1 | `1 + 1` | `[0,1,1,2]` |
| Return | - | - | `dp[3]` | `2` |

Intermediate conceptual grid (`-` means not processed, `X:0` an obstacle):

| Stage | Grid row 0 | Grid row 1 | Grid row 2 |
|---|---|---|---|
| After row 0 | `[1,1,1]` | `[-,-,-]` | `[-,-,-]` |
| After row 1 | `[1,1,1]` | `[1,X:0,1]` | `[-,-,-]` |
| After row 2 | `[1,1,1]` | `[1,X:0,1]` | `[1,1,2]` |

## Complexity

Under the usual unit-cost arithmetic model, time is `O(R*C)` and auxiliary
space is `O(C)`. Initialization and the debug print each take `O(C)` time;
the print formats the list but does not change it. The input grid is not copied.
Python integers are arbitrary precision: if intermediate counts require up to
`B` bits, additions cost up to `O(B)`, so the DP bound becomes `O(R*C*B)`
bit work and `O(C*B)` bits. The final-answer limit alone does not bound every
intermediate count when later obstacles block paths.

## Edge cases

- `[[1]]` seeds zero, prints `[0,0]`, and returns `0`.
- `[[0]]` seeds one, prints `[0,1]`, and returns `1`.
- `[[0,1],[0,0]]` returns `1`; the blocked top-row route contributes nothing.
- A blocked destination is reset to zero; a blocked start cannot seed paths.
- Empty or ragged grids are excluded by the rectangular, nonempty constraints.
