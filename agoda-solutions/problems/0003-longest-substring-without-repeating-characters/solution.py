class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxLength = 0
        start, end = 0, 0
        charMap = {}

        while end < len(s):
            if s[end] in charMap and charMap[s[end]] >= start:
                maxLength = max(maxLength, end - start)
                start = charMap[s[end]] + 1
            charMap[s[end]] = end
            end += 1
        return max(maxLength, end - start)

"""
## Problem

Find the length of the longest substring that contains no repeated characters.

## Algorithm

Use a sliding window. `start` is the beginning of the current window and `end`
extends the window one character at a time. Store the latest index of every
character. If a character appears again inside the current window, move `start`
just after its previous position.

The final `max(...)` is important because it also records the last window after
the loop finishes.

## Example

For `"abcabcbb"`:

1. The window grows to `"abc"` and has length `3`.
2. The next `"a"` repeats, so `start` moves after the old `"a"`.
3. The window continues from `"bca"` and later `"cab"`.

The answer remains `3`.

## Dry Run: `"abcabcbb"`

Initial state: `start = 0`, `maxLength = 0`, `charMap = {}`.

| Character / position | Action | Window / result |
|---|---|---|
| `a` at `0` | Store position `0` | Start `0`, length `1` |
| `b` at `1` | Store position `1` | Window `ab`, length `2` |
| `c` at `2` | Store position `2` | Window `abc`, length `3` |
| `a` at `3` | Repeat found; move `start` to `1` | Window `bca`, length `3` |
| `b` at `4` | Repeat; move `start` to `2` | Window `cab`, length `3` |
| `c` at `5` | Repeat; move `start` to `3` | Window `abc`, length `3` |
| Remaining `bb` | Start moves past each repeated `b` | Maximum stays `3` |

Final result: `maxLength = 3`.

## Complexity

- Time: `O(n)`
- Space: `O(min(n, alphabet size))`

## Edge Cases

- `""` returns `0`.
- `"bbbbb"` shrinks the window to one character each time.
- `"pwwkew"` returns `3` (`"wke"`).
"""
        
