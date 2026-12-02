# 408. Valid Word Abbreviation

[Question](question.md) | [Solution](solution.py)

## Approach

Read the abbreviation once while tracking how much of the word it consumes.
A literal must match the current word character. A numeric run is one skip:
reject a leading zero, accumulate the whole number, and reject overshooting the
word. After all abbreviation characters, the word must be consumed exactly.

## DP state / transition

Not DP. `position` is the next word index and `index` the next abbreviation
index; both start at 0. For a number, build
`skipped = skipped * 10 + int(abbr[index])`, then add it to `position`.
For a matching literal increment both indices. A mismatch, overshoot, or leading
zero returns `False` immediately; otherwise return `position == len(word)`.

## Dry run

From the question: `word = "internationalization"`, `abbr = "i12iz4n"`.
Initially `(position, index) = (0,0)` and `len(word) = 20`.

| Abbreviation part | `index` before -> after | Action | `position` before -> after |
|---|---|---|---|
| `i` | 0 -> 1 | Match `word[0]` | 0 -> 1 |
| `12` | 1 -> 3 | Build skip 1, then 12 | 1 -> 13 |
| `i` | 3 -> 4 | Match `word[13]` | 13 -> 14 |
| `z` | 4 -> 5 | Match `word[14]` | 14 -> 15 |
| `4` | 5 -> 6 | Skip 4 | 15 -> 19 |
| `n` | 6 -> 7 | Match `word[19]` | 19 -> 20 |

The abbreviation is exhausted and `20 == len(word)`, so return `True`.

The question's `word = "apple"`, `abbr = "a2e"` illustrates a mismatch:

| Step | `index` | `position` | Outcome |
|---|---:|---:|---|
| Initialize | 0 | 0 | Continue |
| Match `a` | 1 | 1 | Continue |
| Parse skip 2 | 2 | 3 | Still within word |
| Read `e` | 2 | 3 | `word[3]` is `l`; return `False` |

## Complexity

Time `O(len(abbr))`, since every abbreviation character is consumed once and
word characters are indexed rather than scanned over skipped ranges.
Auxiliary space `O(1)` under the bounded numeric constraints; no slices/copies.

## Edge cases

- `"apple"` / `"5"` is valid: an all-numeric abbreviation can consume the word.
- `"apple"` / `"a04"` and `"a0pple"` are invalid abbreviations, not excluded
  inputs: leading zeroes must be detected.
- `"a"` / `"2147483647"` returns `False` after parsing the oversize skip.
- Ending before consuming the whole word fails the final equality check.
- Empty inputs, non-ASCII characters, and overflowing numeric runs are excluded
  by the problem's constraints.
