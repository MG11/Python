# 3178. Find the Child Who Has the Ball After K Seconds

[Question](question.md) | [Solution](solution.py)

## Approach

A one-way traversal from one endpoint to the other takes `n - 1` seconds.
Divide elapsed time into complete traversals and an offset into the next
traversal. An even number of completed traversals places the ball on the
forward leg; an odd number places it on the backward leg. Reflect the offset
for a backward leg instead of simulating every second.

## DP state / transition

This is not DP; it is a direct arithmetic computation:

```text
traversals, offset = divmod(k, n - 1)
answer = offset                         if traversals is even
answer = n - 1 - offset                 if traversals is odd
```

The full round-trip period is `2 * (n - 1)`, not `n - 1`.
Children use zero-based indices.

## Dry run

Use the question example `n = 3`, `k = 5`.

| Computation | Value | Meaning |
|---|---|---|
| `n - 1` | `2` | Seconds per one-way traversal |
| `divmod(5, 2)` | `(2, 1)` | Two complete traversals, one extra second |
| `traversals % 2` | `0` | Forward leg |
| Return `offset` | `1` | Child holding the ball |

The following simulation explains the movement; the implementation computes
the answer directly rather than running this loop.

| Time in seconds | Child | Next direction |
|---|---|---|
| `0` | `0` | Right |
| `1` | `1` | Right |
| `2` | `2` | Left |
| `3` | `1` | Left |
| `4` | `0` | Right |
| `5` | `1` | Right |

Return `1`.

## Complexity

Time and auxiliary space are both `O(1)` under the question's bounded integer
constraints.

## Edge cases

- `n = 2`, `k = 50` returns `0`; the holder alternates every second.
- An exact multiple of `n - 1` lands on an endpoint, selected by traversal
  parity.
- The question requires `n >= 2`; `n = 1` would divide by zero.
- Although the question requires `k >= 1`, the same formula also gives `0`
  for `k = 0`.
