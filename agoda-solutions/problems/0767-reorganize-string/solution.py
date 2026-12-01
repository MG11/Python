from collections import Counter


class Solution:
    def reorganizeString(self, s: str) -> str:
        counts = Counter(s)
        if max(counts.values()) > (len(s) + 1) // 2:
            return ""
        result = [""] * len(s)
        index = 0
        for char, count in counts.most_common():
            for _ in range(count):
                if index >= len(s):
                    index = 1
                result[index] = char
                index += 2
        return "".join(result)

"""
## Problem

Reorganize a string so no two equal letters are adjacent.

## Algorithm

Count frequencies and reject the string if the most frequent character appears
more than `(n + 1) // 2` times.

Otherwise, place characters in even array positions first, moving to odd
positions if the end is reached. This separates letters in frequency order.

## Complexity

- Time: `O(n)` for ordinary string lengths after counting
- Space: `O(n)`

## Dry Run: `"aab"`

Initial counts: `a = 2`, `b = 1`.

`max(count) = 2 <= (3 + 1) // 2 = 2`, so a result is possible.

| Character | Placement indices | Array state |
|---|---|---|
| `a` | `0`, then `2` | `[a, "", a]` |
| `b` | `1` | `[a, b, a]` |

Final result: `"aba"`.

## Example

`"aab"` can become `"aba"`.

## Edge Cases

- `"aaab"` returns `""`.
- `"a"` returns `"a"`.
"""
