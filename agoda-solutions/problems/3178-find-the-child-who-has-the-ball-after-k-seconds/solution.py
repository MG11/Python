class Solution:
    def numberOfChild(self, n: int, k: int) -> int:
        traversals, offset = divmod(k, n - 1)
        return offset if traversals % 2 == 0 else n - 1 - offset


class Solution:
    def numberOfChild(self, n: int, k: int) -> int:
        t = k % (2 * (n - 1))
        return t if t <= n - 1 else 2 * (n - 1) - t

"""
## Problem

Find the child holding the ball after `k` seconds while it moves back and forth
from index `0` to `n - 1`.

## Algorithm

The path repeats every `n - 1` seconds forward and then again backward.
Use `divmod(k, n - 1)`:

- An even traversal is moving forward.
- An odd traversal is moving backward.

## Complexity

- Time: `O(1)`
- Space: `O(1)`

## Dry Run: `n = 3`, `k = 5`

Initial state: path period = `n - 1 = 2`.

| Traversal `divmod(k, 2)` | Child position |
|---|---:|
| Complete traversals `= 2` | Even, currently forward path |
| Remainder `= 1` | Move one child to the right |

Forward positions repeat `0 -> 1 -> 2 -> 1 -> 0 -> 1`.

After 5 seconds, the ball is at child `1`.

Final result: `1`.

## Example

For `n = 4`, `k = 5`:

- `5 = 2 complete sections + 1`
- The ball is backward on traversal `2`, so offset `n - 1 - 1 = 2`.

## Edge Cases

- `n == 1` is not valid under the normal constraints.
- `k = 0` returns `0`.
"""
