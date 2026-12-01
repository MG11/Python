class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        stack = []
        for char in s:
            if stack and stack[-1][0] == char:
                stack[-1][1] += 1
            else:
                stack.append([char, 1])
            if stack[-1][1] == k:
                stack.pop()
        return "".join(char * count for char, count in stack)

"""
## Problem

Repeatedly remove groups of `k` adjacent identical characters.

## Algorithm

Use a stack of `[character, count]` runs.

- If the next character matches the stack top, increment its count.
- Otherwise, create a new run.
- If a run reaches `k`, remove it.

Removing a run may expose a previous run of the same character, but the stack
still maintains that run so later characters can merge correctly.

## Complexity

- Time: `O(n)`
- Space: `O(n)`

## Dry Run: `s = "abcd"`, `k = 2`

| Character | Stack action | Stack / result |
|---|---|---|
| `a` | Start run `a` | `[["a", 1]]` |
| `b` | Start run `b` | `[["a",1], ["b",1]]` |
| `c` | Start run `c` | `["a","b","c"]` runs |
| `d` | Start run `d` | `["a","b","c","d"]` runs |

No run reaches count `2`.

Final result: `"abcd"`.

## Example

For `"deeedbbcccb"` and `k = 3`, `"eee"` and `"ccc"` are removed, followed
by the resulting `"dbbdb"`; the final removal behavior produces `"dbd"` in
the standard result.

## Edge Cases

- `k == 1` removes every character.
- No removable group returns the original string.
"""
