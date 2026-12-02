# 75. Sort Colors

[Question](question.md) | [Solution](solution.py)

## Approach

Partition in two directional passes: first move every zero to the left, then
move every two to the right. With only three allowed values, the remaining
middle consists of ones. This is the preserved two-pass implementation, not
the optional one-pass Dutch-national-flag solution.

## DP state / transition

Not DP: in-place partitioning with two indices per pass.

- If the length is below two, return immediately.
- First pass: initialize `start = end = 0`. If `nums[start]` is not zero,
  advance `end` until a zero or the last index; swap if a zero was found.
  Increment both indices after each outer iteration.
- Second pass: reset both indices to `n - 1`. If `nums[start]` is not two,
  move `end` left until a two or index zero; swap if a two was found.
  Decrement both indices after each outer iteration.
- Each outer loop is controlled by `end`, so exhausting its search ends
  that pass even when `start` has not visited every position.

The first pass grows the zero prefix; the second grows the two suffix.
The method modifies the input and returns `None`.

## Dry run

For `[2,0,2,1,1,0]`, each row shows one complete outer iteration.
The `end` search column shows its value before the final increment/decrement.

| Pass / step | `(start,end)` before | `end` search | Action | Array after | Next `(start,end)` |
|---|---|---|---|---|---|
| Initialize | (0,0) | - | - | `[2,0,2,1,1,0]` | (0,0) |
| Zero pass 1 | (0,0) | 0 -> 1 | Swap indices 0,1 | `[0,2,2,1,1,0]` | (1,2) |
| Zero pass 2 | (1,2) | 2 -> 3 -> 4 -> 5 | Swap indices 1,5 | `[0,0,2,1,1,2]` | (2,6) |
| Reset | (2,6) | - | First loop ends; reset | `[0,0,2,1,1,2]` | (5,5) |
| Two pass 1 | (5,5) | No search | Already two | `[0,0,2,1,1,2]` | (4,4) |
| Two pass 2 | (4,4) | 4 -> 3 -> 2 | Swap indices 4,2 | `[0,0,1,1,2,2]` | (3,1) |
| Two pass 3 | (3,1) | 1 -> 0 | No two found; no swap | `[0,0,1,1,2,2]` | (2,-1) |
| Return | (2,-1) | - | Second loop ends | `[0,0,1,1,2,2]` | `None` |

## Complexity

Time is `O(n)`, despite nested loops: `end` moves monotonically across each
pass and is reset only between passes. Auxiliary space is `O(1)`;
swaps use constant-size temporaries and no array slicing or copies.

## Edge cases

- `[2]` returns immediately without changing the array.
- `[2,0,1]` becomes `[0,1,2]`.
- `[1,1,0,2]` becomes `[0,1,1,2]`.
- All-equal arrays remain unchanged; unsuccessful searches stop at a boundary.
- The source comments mention length zero, which also returns immediately,
  but empty arrays are excluded by `n >= 1`. Values outside 0/1/2 are invalid.
