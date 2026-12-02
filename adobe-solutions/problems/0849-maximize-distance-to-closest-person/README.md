# 849. Maximize Distance to Closest Person

[Question](question.md) | [Solution](solution.py)

## Approach

Visit occupied seats. A boundary gap is best at the row's end. Between occupied
indices `a` and `b`, the best available seat lies in the middle and has nearest
distance `(b-a)//2`.

## State and updates

`previous=-1` indicates no occupied seat seen. At the first occupied index `i`,
initialize `best=i` for the leading gap. At later occupied indices update
`best=max(best,(i-previous)//2)`. Set `previous=i` each time.
Finally compare with `len(seats)-1-previous` for the trailing gap.

## Dry run

`[0,0,1,0,0,0,0,1,0]`.

| Occupied index / phase | Candidate distance | best |
|---|---|---|
| First occupied index 2 | Leading gap: 2 | 2 |
| Next occupied index 7 | Interior: `(7-2)//2 = 2` | 2 |
| End of row, index 8 | Trailing gap: `8-7 = 1` | 2 |

Return 2; an empty seat at index 0, 4, or 5 achieves it.

## Why it works

Every empty seat belongs to a leading, interior, or trailing gap. Within each
gap the formula gives its maximum attainable nearest-person distance. Taking
the maximum of all gap optima therefore gives the global optimum.

## Complexity and edge cases

`O(n)` time, `O(1)` space. Adjacent occupied seats give candidate zero.
Only one occupied seat is valid and leaves just two boundary candidates.
An all-empty or all-occupied row is excluded. Two distance arrays would also
work but use `O(n)` space unnecessarily.
