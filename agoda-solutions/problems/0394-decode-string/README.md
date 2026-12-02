# 394. Decode String

[Question](question.md) | [Solution](solution.py)

## Approach

Push individual input characters onto one stack until a closing bracket.
Pop the segment into `decoded_string` in reverse order, remove `[`, then pop
preceding digits from right to left using decimal place values. Push the segment
back in forward order `k` times. Inner groups therefore expand before outer ones.
Finally join all stack characters.

## DP state / transition

Not DP. `stack` holds the expanded prefix plus unfinished digits/brackets.
At `]`, temporary `decoded_string` holds the reversed segment; `base` and `k`
reconstruct the count with `k += int(popped_digit) * base`, `base *= 10`.
Each expansion replaces its count, brackets, and segment with decoded characters.

## Dry run

From the question: `s = "3[a2[c]]"`. Stack contents are shown concatenated;
initially the stack is empty.

| Input index / character | Action | Stack afterward |
|---|---|---|
| 0 / `3` | Push digit | `3` |
| 1 / `[` | Push bracket | `3[` |
| 2 / `a` | Push letter | `3[a` |
| 3 / `2` | Push digit | `3[a2` |
| 4 / `[` | Push bracket | `3[a2[` |
| 5 / `c` | Push letter | `3[a2[c` |
| 6 / `]` | Pop `['c']`, remove `[`, read `k = 2`; push `cc` | `3[acc` |
| 7 / `]` | Pop `['c','c','a']`, remove `[`, read `k = 3`; push `acc` three times | `accaccacc` |

Joining returns `"accaccacc"`. In the question's `"10[a]"`, after popping
the segment the digit loop pops `0` with `base = 1` (`k = 0`), then `1`
with `base = 10` (`k = 10`), so ten copies of `a` are pushed.

## Complexity

Let `L` be encoded length, `M` decoded length, and `D` nesting depth.
Time is `O(L + (D+1)*M)` as a safe worst-case bound: expanded characters
may be popped and pushed again at each enclosing level, even for count 1.
It is not generally just `O(M)`. Auxiliary space is `O(L+M)` for the stack
and temporary segment; the final join also allocates `O(M)` output.
No slices are used, but expansions explicitly copy characters.

## Edge cases

- Nested groups are expanded inside out.
- Multi-digit counts work through place values, including `"10[a]"`.
- Plain letters remain on the stack and join unchanged.
- Adjacent groups and trailing letters work, as in `"2[abc]3[cd]ef"`.
- Unbalanced brackets, missing counts, zero counts, and digit literals are
  outside the valid-input contract; the parser does not validate them.
