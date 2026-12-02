# 726. Number of Atoms

[Question](question.md) | [Solution](solution.py)

## Approach

Parse right to left so a numeric suffix is known before its atom or group.
Maintain the product of active enclosing group multipliers. Each atom can add
its final multiplied count directly to one `Counter`, without merging nested
maps. Sort atom names and append counts greater than one to produce the result.

## DP state / transition

Not DP. Initialize `counts = Counter()`, `multipliers = []`,
`multiplier = repeat = 1`, and `index = len(formula)-1`.

- Digits: scan a complete run backward and parse its slice into pending `repeat`.
- `)`: push the old `multiplier`, multiply it by `repeat`, then reset `repeat`.
- `(`: restore the old multiplier by popping the stack.
- Atom: scan lowercase letters back to the uppercase start, slice the name,
  add `multiplier * repeat`, then reset `repeat = 1`.

The index moves backward over each token. Valid syntax guarantees balanced
parentheses and an uppercase start for every atom name.

## Dry run

From the question: `formula = "K4(ON(SO3)2)2"`.
Initial state is `index = 12`, `multiplier = 1`, `repeat = 1`, empty
stack and counter. Stack entries below are saved outer multipliers.

| Token index / token (scan order) | Action | Next index | `repeat` | `multiplier` | Stack | `counts` |
|---|---|---:|---:|---:|---|---|
| 12 / `2` | Parse pending suffix | 11 | 2 | 1 | `[]` | `{}` |
| 11 / `)` | Enter outer group | 10 | 1 | 2 | `[1]` | `{}` |
| 10 / `2` | Parse pending suffix | 9 | 2 | 2 | `[1]` | `{}` |
| 9 / `)` | Enter inner group | 8 | 1 | 4 | `[1,2]` | `{}` |
| 8 / `3` | Parse pending suffix | 7 | 3 | 4 | `[1,2]` | `{}` |
| 7 / `O` | Add `4 * 3 = 12` | 6 | 1 | 4 | `[1,2]` | `{O:12}` |
| 6 / `S` | Add `4 * 1 = 4` | 5 | 1 | 4 | `[1,2]` | `{O:12,S:4}` |
| 5 / `(` | Restore multiplier | 4 | 1 | 2 | `[1]` | `{O:12,S:4}` |
| 4 / `N` | Add `2 * 1 = 2` | 3 | 1 | 2 | `[1]` | `{O:12,S:4,N:2}` |
| 3 / `O` | Add `2 * 1 = 2` | 2 | 1 | 2 | `[1]` | `{O:14,S:4,N:2}` |
| 2 / `(` | Restore multiplier | 1 | 1 | 1 | `[]` | `{O:14,S:4,N:2}` |
| 1 / `4` | Parse pending suffix | 0 | 4 | 1 | `[]` | `{O:14,S:4,N:2}` |
| 0 / `K` | Add `1 * 4 = 4` | -1 | 1 | 1 | `[]` | `{O:14,S:4,N:2,K:4}` |

Sorted names are `K, N, O, S`; return `"K4N2O14S4"`.
Unlike the source comment's dry run, the actual scan of `"H2O"` visits
`O`, then `2`, then `H`: counts become `{O:1}`, then remain unchanged,
then become `{O:1,H:2}`.

## Complexity

Let `L` be formula length, `A` distinct atom names, `B` maximum name length,
and `R` output length. Parsing takes `O(L)`, including the total lengths of
numeric/name slices and name hashing. Sorting costs up to `O(A log A * B)`
for string comparisons; formatting and joining cost `O(R)`. With bounded
name-comparison cost this is commonly written `O(L + A log A + R)`.
Counts fit 32-bit integers by contract.

Auxiliary storage is `O(L+A)` for saved multipliers, copied name keys, transient
slices, and sorted names. Output construction additionally uses `O(R)` storage,
including strings materialized by `join`. Nested groups do not copy count maps.

## Edge cases

- Missing suffix means count 1; counts of 1 are omitted in the output.
- Multi-letter names and multi-digit counts work: the question's
  `"(He12O)10"` gives `"He120O10"`.
- Repeated atoms accumulate in the same counter entry.
- Nested groups restore the previous multiplier rather than dividing it.
- Malformed formulas, empty input, zero multipliers, and unbalanced parentheses
  are excluded; the implementation assumes valid syntax.
