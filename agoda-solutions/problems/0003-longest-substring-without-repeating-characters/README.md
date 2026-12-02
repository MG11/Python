# 3. Longest Substring Without Repeating Characters

[Question](question.md) | [Solution](solution.py)

## Approach

Scan a sliding window with no duplicate characters. Keep each character's latest
index, including occurrences outside the window. A duplicate inside the window
moves its left boundary just past the previous occurrence; an older occurrence
must not move that boundary backwards.

## DP state / transition

Not DP: this is a sliding-window algorithm.

- Initialize `start = end = maxLength = 0` and `charMap = {}`.
- Before processing `s[end]`, the current window is `s[start:end]`.
- If `charMap[s[end]] >= start`, first record
  `maxLength = max(maxLength, end - start)`, then move
  `start = charMap[s[end]] + 1`.
- Store `charMap[s[end]] = end` and increment `end`.
- Return `max(maxLength, end - start)` to include the final window.

The code updates `maxLength` only on an in-window repeat, not on every character.

## Dry run

For `"abba"`, states below are after processing each character.

| Step | Previous occurrence / action | `start` | `end` | `charMap` | Window | `maxLength` |
|---|---|---:|---:|---|---|---:|
| Initialize | No characters | 0 | 0 | `{}` | `""` | 0 |
| `a` at 0 | New; store index | 0 | 1 | `{a:0}` | `"a"` | 0 |
| `b` at 1 | New; store index | 0 | 2 | `{a:0,b:1}` | `"ab"` | 0 |
| `b` at 2 | Index 1 is inside; record length 2, move start | 2 | 3 | `{a:0,b:2}` | `"b"` | 2 |
| `a` at 3 | Index 0 is outside; keep start | 2 | 4 | `{a:3,b:2}` | `"ba"` | 2 |
| Return | `max(2, 4 - 2)` | 2 | 4 | Unchanged | `"ba"` | 2 |

Result: `2`.

## Complexity

For `n = len(s)` and `k` distinct characters, expected time is `O(n)` using
dictionary operations and auxiliary space is `O(k)`, bounded by
`O(min(n, alphabet size))`. Window notation above is explanatory: the code does
not slice or copy substrings.

## Edge cases

- `""` skips the loop and returns `0`; empty strings are allowed.
- `"pwwkew"` returns `3`; only contiguous windows count.
- `"abcabcbb"` returns `3`.
- `"abba"` demonstrates why a stale occurrence cannot move `start` backwards.
- Letters, digits, symbols, and spaces are all treated as characters.
