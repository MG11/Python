class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        stack = []
        result = [0]*len(temperatures)
        for i in range(len(temperatures)):
            while len(stack) and temperatures[stack[-1]] < temperatures[i]:
                position = stack[-1]
                stack.pop()
                result[position] = i - position
            stack.append(i)
        return result

"""
## Problem

For each day, find how many days later a warmer temperature appears.

## Algorithm

Use a stack of unresolved indices in decreasing-temperature order.

When today's temperature is higher than the temperature at the stack top,
pop that day and calculate `today - popped_index`. The next warmer day has
been found for that index.

## Complexity

- Time: `O(n)`
- Space: `O(n)`

## Dry Run: `[73, 74, 75, 71, 69, 72, 76, 73]`

The stack stores unresolved indices.

| Today index / temperature | Resolved indices | Result updates |
|---:|---|---|
| `0 / 73` | None | Push `0` |
| `1 / 74` | `0` | `result[0] = 1` |
| `2 / 75` | `1` | `result[1] = 1` |
| `5 / 72` | None | Push `5` |
| `6 / 76` | `5, 4, 3, 2` | `1,1,2,4` respectively |
| `7 / 73` | None | Final unresolved values remain `0` |

Final result: `[1, 1, 4, 2, 1, 1, 0, 0]`.

## Example

`[73, 74, 75, 71]` returns `[1, 1, 1, 0]`.

## Edge Cases

- No warmer day remains `0`.
- Equal temperatures do not resolve until a strictly warmer value appears.
"""
