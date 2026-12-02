# 1209. Remove All Adjacent Duplicates in String II

[Question](question.md) | [Solution](solution.py)

## Approach

Keep a stack of `[character, count]` runs for the processed prefix after
removals. Extend the top run if the next character matches it; otherwise push
a new run. Pop a run as soon as its count reaches `k`. Popping exposes the
previous run so later input can trigger cascading removals.
Finally, expand and join the surviving runs.

## DP state / transition

This is not DP. The stack starts empty. For each input character:

1. If it matches the top character, increment the top count; otherwise push
   `[character, 1]`.
2. If the top count equals `k`, pop it.

At the end of each iteration every stored count is less than `k`, and
neighboring stack entries represent different characters.

## Dry run

Use the question example `s = "deeedbbcccbdaa"`, `k = 3`.
Notation `d:2` means a stack run `["d", 2]`; stacks are shown bottom to top.

| Index | Character | Action | Stack afterward |
|---|---|---|---|
| Initial | None | Initialize | `[]` |
| `0` | `d` | Push | `[d:1]` |
| `1` | `e` | Push | `[d:1, e:1]` |
| `2` | `e` | Increment | `[d:1, e:2]` |
| `3` | `e` | Count reaches `3`; pop `e` | `[d:1]` |
| `4` | `d` | Merge with exposed `d` | `[d:2]` |
| `5` | `b` | Push | `[d:2, b:1]` |
| `6` | `b` | Increment | `[d:2, b:2]` |
| `7` | `c` | Push | `[d:2, b:2, c:1]` |
| `8` | `c` | Increment | `[d:2, b:2, c:2]` |
| `9` | `c` | Count reaches `3`; pop `c` | `[d:2, b:2]` |
| `10` | `b` | Count reaches `3`; pop `b` | `[d:2]` |
| `11` | `d` | Count reaches `3`; pop `d` | `[]` |
| `12` | `a` | Push | `[a:1]` |
| `13` | `a` | Increment | `[a:2]` |

Expand the surviving run and return `"aa"`.

## Complexity

For input length `n`, time is `O(n)`: each character causes constant stack
work, and reconstruction emits at most `n` characters.
Auxiliary space is `O(n)` in the worst case, with output length at most `n`.

## Edge cases

- `"abcd"`, `k = 2` has no deletions and returns `"abcd"`.
- `"aaaa"`, `k = 2` deletes both pairs and returns `""`.
- Cascading groups can involve characters separated in the original input,
  as the `b` and `d` removals in the table show.
- If `k` exceeds the string length, no group can be removed.
- The question requires `k >= 2`; the implementation also removes every
  character for `k = 1`, but that is outside the stated constraints.
