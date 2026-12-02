# 849. Maximize Distance to Closest Person

[Question](question.md) | [Solution](solution.py)

## Approach

The preserved accepted solution computes distances to the closest person on
each side, then takes the smaller directional distance at each seat.
The answer is the largest of those nearest-person distances.

## State and updates

The left-to-right pass builds `arr1`, storing zero for an occupied seat,
distance from `last_person` for an empty seat with a person to its left,
or `math.inf` if no such person exists. The right-to-left pass builds
`arr2` analogously, then reverses it to align indices. The final pass updates
`ans=max(ans,min(arr1[i],arr2[i]))`.

## Dry run

`[0,0,1,0,0,0,0,1,0]`.

`inf` means there is no occupied seat in that direction.

| Index | Seat | arr1 (left) | arr2 (right) | Nearest | ans |
|---|---|---|---|---|---|
| 0 | 0 | inf | 2 | 2 | 2 |
| 1 | 0 | inf | 1 | 1 | 2 |
| 2 | 1 | 0 | 0 | 0 | 2 |
| 3 | 0 | 1 | 4 | 1 | 2 |
| 4 | 0 | 2 | 3 | 2 | 2 |
| 5 | 0 | 3 | 2 | 2 | 2 |
| 6 | 0 | 4 | 1 | 1 | 2 |
| 7 | 1 | 0 | 0 | 0 | 2 |
| 8 | 0 | 1 | inf | 1 | 2 |

Return 2; an empty seat at index 0, 4, or 5 achieves it.

## Why it works

Each directional scan remembers the closest occupied seat encountered in that
direction. Every person is either left or right of a seat, so the minimum of
the two directional distances is its true nearest-person distance. Maximizing
this value chooses an optimal empty seat; occupied seats contribute only zero.

## Complexity and edge cases

`O(n)` time, `O(n)` auxiliary space for the two distance arrays.
Only one occupied seat is valid and leaves just two boundary candidates.
An all-empty or all-occupied row is excluded. Because some person exists,
the minimum directional distance at any valid empty seat is finite.
A gap-based scan could use constant auxiliary space, but this collection
preserves the user's accepted two-array implementation.
