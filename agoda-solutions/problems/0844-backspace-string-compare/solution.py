"""
traverse both strings from reverse and skip next character if current character is #. compare character at each step for both strings.
"""

class Solution(object):
    def backspaceCompare(self, S, T):
        def F(S):
            skip = 0
            for x in reversed(S):
                if x == '#':
                    skip += 1
                elif skip:
                    skip -= 1
                else:
                    yield x

        return all(x == y for x, y in itertools.zip_longest(F(S), F(T)))

"""
## Problem

Compare two strings after processing `#` as a backspace.

## Algorithm

Traverse each string backward with a generator:

- `#` increases a skip count.
- A normal character is skipped if the current backspace count is positive.
- Otherwise it is yielded.

`zip_longest` compares the visible characters from both strings.

## Complexity

- Time: `O(len(S) + len(T))`
- Space: `O(1)` excluding the iterators

## Dry Run: `S = "ab#c"`, `T = "ad#c"`

| String | Backward processing | Visible characters |
|---|---|---|
| `S` | `c` visible, `#` skips `b`, `a` visible | `"ac"` |
| `T` | `c` visible, `#` skips `d`, `a` visible | `"ac"` |

Both generators yield the same sequence:

| Position | `S` | `T` | Match |
|---:|---|---|---|
| `0` | `c` | `c` | Yes |
| `1` | `a` | `a` | Yes |

Final result: `true`.

## Examples

- `"ab#c"` and `"ad#c"` both become `"ac"`: `true`.
- `"a#c"` and `"b"` become `"c"` and `"b"`: `false`.

## Edge Cases

- Consecutive backspaces cancel characters.
- Backspaces beyond the start have no effect.
"""

