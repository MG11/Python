# 767. Reorganize String

[Question](question.md) | [Solution](solution.py)

## Approach

Count character frequencies. If the largest exceeds `ceil(n/2)`, there are
not enough other characters to separate its occurrences, so return `""`.
Otherwise place whole character groups in descending frequency order into even
indices, then odd indices. This is a fixed placement construction, not a heap
that repeatedly selects the next character.

Within either parity, repeated letters are two positions apart. Frequency order
and the maximum-count bound also prevent a group that crosses the even-to-odd
boundary from occupying adjacent positions.

## DP state / transition

Not DP. `counts` is a `Counter`, `result` starts as `[""] * n`, and
`index = 0`. Iterate through `counts.most_common()`. For each occurrence:
if `index >= n`, reset it to 1; assign `result[index] = char`; increment
`index` by 2. Join the list after all placements.
Equal-frequency groups follow the counter's first-occurrence order.

## Dry run

From the question: `s = "aab"`. Counts are `{a:2,b:1}` and
`2 <= (3+1)//2 = 2`, so continue. Initially
`result = ["","",""]`, `index = 0`.

| Character / occurrence | `index` before | Placement action | `result` afterward | Next `index` |
|---|---:|---|---|---:|
| a / first | 0 | Place at 0 | `["a","",""]` | 2 |
| a / second | 2 | Place at 2 | `["a","","a"]` | 4 |
| b / first | 4 | Reset to 1, place at 1 | `["a","b","a"]` | 3 |

Join and return `"aba"`.

The question's `s = "aaabbc"` also shows a longer placement:
counts `{a:3,b:2,c:1}` pass the bound `3 <= 3`.

| Step | Placed index | Result afterward | Next `index` |
|---|---:|---|---:|
| Initialize | None | `["","","","","",""]` | 0 |
| a | 0 | `["a","","","","",""]` | 2 |
| a | 2 | `["a","","a","","",""]` | 4 |
| a | 4 | `["a","","a","","a",""]` | 6 |
| b | 1 (reset from 6) | `["a","b","a","","a",""]` | 3 |
| b | 3 | `["a","b","a","b","a",""]` | 5 |
| c | 5 | `["a","b","a","b","a","c"]` | 7 |

The actual returned arrangement is `"ababac"`; the contract permits any valid
arrangement.

## Complexity

For length `n` and `A` distinct characters, time is `O(n + A log A)`:
counting, sorting all groups with `most_common()`, placement, and final join.
Auxiliary space is `O(n+A)` for the result list, counter, and sorted group list,
plus `O(n)` for the returned string. Since `A <= 26`, time is `O(n)`.
No input slices are used; the join copies characters into the output string.

## Edge cases

- `"aaab"` fails `3 <= 2` and returns `""` before allocating the result list.
- `"a"` passes and returns `"a"`.
- A maximum frequency exactly at the bound is allowed, as in `"aab"`.
- Ties can yield different valid arrangements depending on first occurrence;
  lexicographically smallest output is not required.
- Empty input is excluded; otherwise `max(counts.values())` would raise.
