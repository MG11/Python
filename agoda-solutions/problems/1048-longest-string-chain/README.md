# 1048. Longest String Chain

[Question](question.md) | [Solution](solution.py)

## Approach

Process a length-sorted copy of the words. For each word, delete each
character in turn to generate all possible predecessors. A present
predecessor can extend its best chain by one. Sorting by length ensures that
every possible predecessor has already been processed.

## DP state / transition

`best[word]` is the longest chain ending at `word`. The dictionary starts
empty, and each new word starts with candidate chain length `1`.

For every deletion position `i`:

```text
predecessor = word[:i] + word[i + 1:]
length = max(length, best.get(predecessor, 0) + 1)
```

After all deletions, assign `best[word] = length` and update
`longest = max(longest, length)`. Return `longest`, initially `0`.
Deleting exactly one character enforces the insertion rule.

## Dry run

Use the question example `["a", "b", "ba", "bca", "bda", "bdca"]`.
It is already in length order. Initialize `best = {}`, `longest = 0`.

| Word | Predecessors generated in deletion order | Useful stored lengths | `best[word]` | `longest` |
|---|---|---|---|---|
| `"a"` | `[""]` | None | `1` | `1` |
| `"b"` | `[""]` | None | `1` | `1` |
| `"ba"` | `["a", "b"]` | `1, 1` | `2` | `2` |
| `"bca"` | `["ca", "ba", "bc"]` | `best["ba"] = 2` | `3` | `3` |
| `"bda"` | `["da", "ba", "bd"]` | `best["ba"] = 2` | `3` | `3` |
| `"bdca"` | `["dca", "bca", "bda", "bdc"]` | `3, 3` for `"bca"`, `"bda"` | `4` | `4` |

Return `4`, for example the chain `"a" -> "ba" -> "bda" -> "bdca"`.

## Complexity

For `N` input words and maximum length `L`, expected time is
`O(N log N + N * L^2)`: each of `L` deletions creates and hashes a string of
length `O(L)`, and sorting also costs time.

Auxiliary space is `O(N + L)` for the sorted reference list, dictionary
entries, and temporary predecessor strings. The dictionary refers to the
original word objects rather than copying their contents. Including the
stored input strings gives the looser `O(N * L)` storage bound.

## Edge cases

- `["abcd", "dbqca"]` has no valid predecessor link: return `1`.
- `["a", "a", "ab"]` returns `2`; duplicates do not increase word length and
  cannot extend one another.
- A single word forms a chain of length `1`.
- Equal length alone cannot establish a predecessor relationship; character
  order must also be preserved.
