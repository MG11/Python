# 202. Happy Number

[Question](question.md) | [Solution](solution.cpp)

## Approach

Treat the sum-of-squared-digits transformation as a deterministic next pointer.
Use Floyd's slow/fast cycle detection instead of storing visited numbers.
Reaching the fixed point 1 means happy; meeting in another cycle means unhappy.

The loop does not stop merely because `fast == 1`: its actual conditions are
`slow != 1 && fast != slow`. This matters when tracing all iterations.

## DP state / transition

Not DP: digit processing plus constant-space cycle detection.

- `getnext(n)` initializes `sum = 0`, then repeatedly takes `x = n % 10`,
  divides `n` by 10, and adds `x*x` to `sum`.
- Let `f(n) = getnext(n)`.
- Initialize `slow = n`, `fast = f(n)`, not both at `n`.
- While `slow != 1` and `fast != slow`, set
  `slow = f(slow)` and `fast = f(f(fast))`.
- Return `fast == 1`.

If slow reaches 1, fast has also reached that fixed point. Otherwise a meeting
identifies the eventual cycle; it is happy only when that meeting value is 1.

## Dry run

For `n = 19`, the digit transformations are
`19 -> 82 -> 68 -> 100 -> 1 -> 1`.

Initial `getnext(19)`:

| Step | Extracted digit | Remaining `n` | `sum` |
|---|---:|---:|---:|
| Initialize | - | 19 | 0 |
| 1 | 9 | 1 | 81 |
| 2 | 1 | 0 | 82 |
| Return | - | 0 | 82 |

Full pointer trace:

| Iteration | Slow update / value | Fast update / value | Next loop condition |
|---|---|---|---|
| Initialize | 19 | `f(19) = 82` | Continue |
| 1 | `f(19) = 82` | `82 -> 68 -> 100` | Continue |
| 2 | `f(82) = 68` | `100 -> 1 -> 1` | Continue: slow is not 1 and differs from fast |
| 3 | `f(68) = 100` | `1 -> 1 -> 1` | Continue |
| 4 | `f(100) = 1` | `1 -> 1 -> 1` | Stop |
| Return | 1 | 1 | `fast == 1`: `true` |

For the unhappy example `n = 2`:

| Iteration | `slow` | `fast` |
|---|---:|---:|
| Initialize | 2 | 4 |
| 1 | 4 | 37 |
| 2 | 16 | 89 |
| 3 | 37 | 42 |
| 4 | 58 | 4 |
| 5 | 89 | 37 |
| 6 | 145 | 89 |
| 7 | 42 | 42 |
| Return | Pointers meet away from 1 | `false` |

## Complexity

A transformation costs `O(d)` for a `d`-digit value. Here the input has at most
10 digits, so its first transformation is at most `10*81 = 810`; subsequent
values stay within a fixed finite range. Thus initial digit work is
`O(log n)` (or `O(1)` digits for `n = 1`), followed by bounded-state cycle
search for the stated 32-bit domain. This is a deterministic bound, not an
expected-time claim. Auxiliary space is `O(1)`; no visited set is allocated.
The sum also fits safely in `int` under these constraints.

## Edge cases

- `n = 1` initializes both pointers to 1, skips the loop, and returns `true`.
- `n = 2` reaches a non-1 cycle and returns `false`.
- The maximum allowed input `2147483647` returns `false`.
- Zero and negative inputs are excluded by the positive-integer constraint;
  no behavior for them is required.
