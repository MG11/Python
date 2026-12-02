# 844. Backspace String Compare

[Question](question.md) | [Solution](solution.py)

## Approach

Scan each string backward with a generator. A `#` erases a character to its
left, so count pending backspaces and skip that many ordinary characters.
Yield only surviving characters. Compare the two streams with
`itertools.zip_longest`; it also detects when one stream has extra characters.
There is no need to construct either edited string.

## DP state / transition

This is not DP. Each generator keeps a `skip` count, initially `0`:

- On `#`, increment `skip`.
- On an ordinary character with `skip > 0`, decrement `skip` without yielding.
- Otherwise, yield that character.

The comparison returns `False` on the first unequal pair, or `True` if both
streams finish together. The judge/local harness supplies `itertools`.

## Dry run

Use the question example `S = "ab#c"`, `T = "ad#c"`.
Each generator starts at the rightmost character with `skip = 0`.
The table expands the generator scans; they run lazily during comparison.

| Scan step | `S` character | `T` character | Action in each generator | `skip` afterward | Yielded pair |
|---|---|---|---|---|---|
| 1 | `c` | `c` | Yield visible character | `0` | `(c, c)` |
| 2 | `#` | `#` | Record a pending deletion | `1` | None |
| 3 | `b` | `d` | Consume the pending deletion | `0` | None |
| 4 | `a` | `a` | Yield visible character | `0` | `(a, a)` |
| End | Exhausted | Exhausted | No unmatched characters | `0` | None |

Both visible texts are `"ac"`; both generators yield `c`, then `a`.
All yielded pairs match, so return `True`.

## Complexity

For input lengths `m` and `n`, worst-case time is `O(m + n)`. Auxiliary space
is `O(1)`: reverse iterators and skip counters do not copy the strings.
Comparison may stop early.

## Edge cases

- `"ab##"` and `"c#d#"` both become empty: `True`.
- `"###"` and `"a##"` also become empty; excess backspaces have no effect.
- `"a#c"` and `"b"` produce different visible characters: `False`.
- Unequal surviving lengths fail because `zip_longest` supplies a missing-side
  sentinel (`None`), which cannot equal a valid character.
