class Solution:
    def climbStairs(self, n: int) -> int:
        if( n== 0 or n == 1 or n == 2):
            return n
        
        secondLast = 1
        Last = 2
        current = 0
        for i in range(n-2):
            current = secondLast + Last
            secondLast = Last
            Last = current
        return current

"""
## Problem

Count the ways to climb `n` stairs when you may take `1` or `2` steps at a time.

## Algorithm

This is Fibonacci-style dynamic programming:

- One stair has `1` way.
- Two stairs have `2` ways.
- Ways for `n` equal `ways(n - 1) + ways(n - 2)`.

Only the previous two values are kept.

## Complexity

- Time: `O(n)`
- Space: `O(1)`

## Dry Run: `n = 2`

Initial state:

| Value | Meaning |
|---|---|
| `n` | `2` stairs |
| `ways(1)` | `1` |
| `ways(2)` | `2` |

The method returns immediately for `n == 2`.

Possible paths:

1. Step `1`, then step `1`.
2. Step `2`.

Final result: `2`.

## Edge Cases

- `n == 0` returns `0` in this implementation.
- `n == 1` returns `1`.
- `n == 2` returns `2`.
"""
        
