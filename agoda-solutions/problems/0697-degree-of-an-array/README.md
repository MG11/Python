# 697. Degree of an Array

[Question](question.md) | [Solution](solution.py)

## Approach

Record each value's frequency and first/last positions. The degree is the
largest frequency. To retain that many occurrences of a degree-achieving value,
a subarray must include its first and last occurrence; their inclusive span is
the shortest possible for that value. Minimize over all values attaining the
degree, not just the first one found.

## DP state / transition

Not DP. Three dictionaries hold `first`, `last`, and `counts`.
For each `(index, value)`, preserve its first position with `setdefault`,
overwrite `last[value]`, and increment `counts[value]`. After the scan,
`degree = max(counts.values())`; return the minimum
`last[value] - first[value] + 1` among entries with that count.

## Dry run

From the question: `nums = [1,2,2,3,1]`.
Initially all three dictionaries are empty.

| Index / value | `first` afterward | `last` afterward | `counts` afterward |
|---|---|---|---|
| 0 / 1 | `{1:0}` | `{1:0}` | `{1:1}` |
| 1 / 2 | `{1:0,2:1}` | `{1:0,2:1}` | `{1:1,2:1}` |
| 2 / 2 | `{1:0,2:1}` | `{1:0,2:2}` | `{1:1,2:2}` |
| 3 / 3 | `{1:0,2:1,3:3}` | `{1:0,2:2,3:3}` | `{1:1,2:2,3:1}` |
| 4 / 1 | `{1:0,2:1,3:3}` | `{1:4,2:2,3:3}` | `{1:2,2:2,3:1}` |

Now `degree = 2`.

| Value | Count | Candidate span | Minimum so far |
|---|---:|---|---:|
| 1 | 2 | `4 - 0 + 1 = 5` | 5 |
| 2 | 2 | `2 - 1 + 1 = 2` | 2 |
| 3 | 1 | Excluded: below degree | 2 |

Return `2`. The inclusive span for value 2 is 2, not 1 as one source
comment suggests.

## Complexity

Expected time `O(n + U) = O(n)` for `U` distinct values.
Auxiliary space `O(U)` for three dictionaries. The final `min` consumes a
generator, not a copied list; no subarray slices are built.

## Edge cases

- The question's `[5]` returns 1.
- When all values are distinct, degree is 1 and every candidate span is 1.
- Ties require comparing spans, as the dry run shows.
- If all values are equal, the full array is required.
- Empty input is excluded; otherwise `max(counts.values())` would raise.
