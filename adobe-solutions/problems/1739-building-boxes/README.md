# 1739. Building Boxes

[Question](question.md) | [Solution](solution.py)

## Approach

Pack cubes into a room corner, where two walls provide free side support.
The most compact complete stack has triangular horizontal layers. Build the
largest complete stack that fits within `n`, then extend its floor boundary
only as far as needed for the remainder. No floating-point roots are needed.

## State and updates

A triangular layer of side `h` has `T(h)=h*(h+1)//2` cubes. A complete
height-`h` stack has `V(h)=h*(h+1)*(h+2)//6` cubes and `T(h)` floor cubes.

`height`, `floor`, and `total` begin at zero. The next complete stack increases
the floor by `height+1` and total by the new floor size. Accept that step while
the new total is at most `n`.

After the complete stack, adding the first extra floor cube makes room for
1 new cube; the second makes room for 2 more, and so on. Increment `extra`
and add it to `total` until capacity reaches `n`. Return `floor+extra`.
Here `total` in the second loop is supported **capacity**, not necessarily
the exact number of cubes finally placed.

## Dry run

`n=14`.

| Step | Height | Floor cubes | Supported capacity |
|---|---|---|---|
| Complete stack 1 | 1 | 1 | 1 |
| Complete stack 2 | 2 | 3 | 4 |
| Complete stack 3 | 3 | 6 | 10 |
| Next full stack would hold 20 | Stop complete phase | 6 | 10 |
| Extra floor cube 1 | Partial boundary | 7 | 11 |
| Extra floor cube 2 | Partial boundary | 8 | 13 |
| Extra floor cube 3 | Partial boundary | 9 | 16 |

Return 9. Eight floor cubes support at most 13, so they cannot fit 14.
With nine floor cubes, omit two optional upper cubes from capacity 16;
the remaining support stays valid.

## Why it works

Corner packing avoids wasting side support on exposed gaps. Compressing layers
toward that corner yields nested, downward-closed layers. For a fixed number
of floor cells, the balanced triangular boundary maximizes successive supported
layers: with `b=T(h)+r`, `0 <= r <= h`, its maximum capacity is
`V(h)+T(r)`. Full triangular layers give `V(h)`; a partial boundary of length
`r` contributes a descending chain of `r, r-1, ..., 1` supported cubes.

The first loop selects the full-stack portion; the second selects the smallest
partial boundary whose triangular contribution covers the remainder.
One fewer floor cube has insufficient capacity, while the constructed capacity
is sufficient. Unneeded upper cubes can be omitted from the top downward,
so capacity at least `n` suffices for exactly `n`.

## Complexity and edge cases

Both height and partial-boundary length are `O(n^(1/3))`; time is
`O(n^(1/3))`, auxiliary space `O(1)`. Small inputs and exact tetrahedral
boundaries need no special case. Integer arithmetic avoids rounding errors
near `n=1000000000`. Binary searching the closed-form capacity is another
option, but incremental integer layers are simpler at this limit.

The local harness independently enumerates small corner floor shapes and
their geometrically supported upper layers, as well as testing large
triangular/tetrahedral boundaries.
