class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        mapping = {"}": "{", ")": "(", "]": "["}
        for c in s:
            if c in mapping and stack and stack[-1] == mapping.get(c):
                stack.pop()
            else:
                stack.append(c)
        return len(stack) == 0

"""
## Problem

Check whether an expression has correctly matched and ordered parentheses.

## Algorithm

Use a stack of opening brackets. For every character:

- If it is a closing bracket and matches the current top opening bracket,
  pop the opening bracket.
- Otherwise, push the character onto the stack.

The expression is valid only if the stack is empty at the end.

## Why It Works

A closing bracket must match the most recently opened unmatched bracket.
A stack gives exactly that last-in, first-out behavior.

## Complexity

- Time: `O(n)`
- Space: `O(n)` for the stack

## Dry Run: `"()[]{}"`

| Character | Stack before | Action | Stack after |
|---|---|---|---|
| `(` | `[]` | Push opening bracket | `["("]` |
| `)` | `["("]` | Matches top; pop | `[]` |
| `[` | `[]` | Push opening bracket | `["["]` |
| `]` | `["["]` | Matches top; pop | `[]` |
| `{` | `[]` | Push opening bracket | `["{"]` |
| `}` | `["{"]` | Matches top; pop | `[]` |

Final stack is empty, so the result is `true`.

## Edge Cases

- `"()"`, `"()[]{}"` return `true`.
- `"(]"`, `"([)]"` return `false`.
- `")"` and `"("` are invalid.
"""

