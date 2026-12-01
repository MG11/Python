class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        for i in range(len(s)):
            if s[i] == "]":
                decoded_string = []
                # get the encoded string
                while stack[-1] != "[":
                    decoded_string.append(stack.pop())
                # pop [ from the stack
                stack.pop()
                base = 1
                k = 0
                # get the number k
                while stack and stack[-1].isdigit():
                    k = k + int(stack.pop()) * base
                    base *= 10
                # decode k[decodedString], by pushing decodedString k times into stack
                while k != 0:
                    for j in range(len(decoded_string) - 1, -1, -1):
                        stack.append(decoded_string[j])
                    k -= 1
            # push the current character to stack
            else:
                stack.append(s[i])

        # get the result from stack
        return "".join(stack)

"""
## Problem

Decode nested strings such as `3[a2[c]]`.

## Algorithm

Use one stack containing characters and brackets. When `]` is encountered:

1. Pop characters until `[`.
2. Pop the bracket.
3. Read the preceding number.
4. Push the decoded substring back into the stack `k` times.

This naturally handles nested encodings because inner `[...]` blocks are
decoded before outer blocks.

## Complexity

- Time: `O(total decoded length)`
- Space: `O(total characters in the stack)`

## Dry Run: `"3[a]2[bc]"`

| Character / block | Stack action | Stack result |
|---|---|---|
| `3` | Push digit | `["3"]` |
| `[` | Push bracket | `["3", "["]` |
| `a` | Push character | `["3", "[", "a"]` |
| `]` | Pop `a`, pop `[`, read `3`, push `aaa` | `["a", "a", "a"]` |
| `2` | Push digit | `["a", "a", "a", "2"]` |
| `[` | Push bracket | `["a", "a", "a", "2", "["]` |
| `b`, `c` | Push characters | `["a", "a", "a", "2", "[", "b", "c"]` |
| `]` | Decode `bc` twice | `["a", "a", "a", "b", "c", "b", "c"]` |

Final result: `"".join(stack) = "aaabcbc"`.

## Example

`3[a2[c]]` becomes `accaccacc`.

## Edge Cases

- `"abc"` remains `"abc"`.
- `"2[abc]3[cd]ef"` becomes `"abcabccdcdcdef"`.
- Valid input is assumed.
"""
