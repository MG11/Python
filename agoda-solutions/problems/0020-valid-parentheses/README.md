# 20. Valid Parentheses

[Question](question.md) | [Solution](solution.py)

## Approach

Use a stack to cancel a closing bracket against a matching top bracket.
Unlike an early-rejection implementation, this code pushes every character
that cannot cancel, including unmatched closing brackets. It scans the entire
string and accepts only when nothing remains.

## DP state / transition

Not DP: stack-based matching.

- Initialize `stack = []` and the closer-to-opener mapping
  `{"}":"{", ")":"(", "]":"["}`.
- For each character `c`, pop only if `c` is a closer, the stack is nonempty,
  and its top equals the mapped opener.
- Otherwise append `c`, even if it is a mismatched closer.
- Return `len(stack) == 0`.

The stack represents the unmatched characters of the processed prefix.
A mismatched closer remains a barrier to successful cancellation.

## Dry run

For `"()[]{}"`:

| Step | Stack before | Action | Stack after |
|---|---|---|---|
| Initialize | - | Create stack | `[]` |
| `(` | `[]` | Push opener | `["("]` |
| `)` | `["("]` | Matching closer; pop | `[]` |
| `[` | `[]` | Push opener | `["["]` |
| `]` | `["["]` | Matching closer; pop | `[]` |
| `{` | `[]` | Push opener | `["{"]` |
| `}` | `["{"]` | Matching closer; pop | `[]` |
| Return | `[]` | Empty stack | `true` |

The implementation's mismatch behavior for `"([)]"`:

| Step | Action | Stack after |
|---|---|---|
| Initialize | Empty stack | `[]` |
| `(` | Push | `["("]` |
| `[` | Push | `["(", "["]` |
| `)` | Top is `[`, not `(`; push closer | `["(", "[", ")"]` |
| `]` | Top is `)`, not `[`; push closer | `["(", "[", ")", "]"]` |
| Return | Stack is nonempty | `false` |

## Complexity

Time is `O(n)` and auxiliary space is `O(n)` in the worst case.
Mapping lookup and end-of-list push/pop are constant-time operations
(amortized for list growth); no string slicing is performed.

## Edge cases

- `"([])"` returns `true` because brackets close in reverse opening order.
- `"]"` is pushed onto an empty stack and returns `false`, without early exit.
- `"("`, present in source comments, leaves an unmatched opener.
- An empty string is excluded by the constraints; this code would return `true`.
- Non-bracket characters are excluded by the input contract.
