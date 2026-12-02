# 5. Longest Palindromic Substring

[Question](question.md) | [Solution](solution.py)

## Approach

Expand around every odd center `(i,i)` and every even center `(i,i+1)`.
Continue while the two characters match. Keep the start and length of the
longest expansion. This is center expansion, not a DP implementation.

## State and updates

In the preserved accepted source, `start` and `end` move outward after every
match. When expansion stops, `[start+1, end)` is the maximal palindrome for
that center and its length is `end-start-1`. On a strict improvement, update
`maxLength` and copy `s[start+1:end]` into `outputString`. Odd and even
expansions are written as separate blocks; comments are preserved.

## Dry run

`s="cabaq"`; indices 0..4.

| Center | Maximal odd palindrome | Even palindrome | Best afterward |
|---|---|---|---|
| 0 (`c`) | `c` | Empty | `c` |
| 1 (`a`) | `a` | Empty | `c` |
| 2 (`b`) | `aba` | Empty | `aba` |
| 3 (`a`) | `a` | Empty | `aba` |
| 4 (`q`) | `q` | Empty | `aba` |

At center 2, match `b`, then the two `a` characters, then stop because
`c != q`. Final boundaries are `start=0`, `end=4`, yielding `s[1:4]`.

## Why it works

Every palindrome has an odd character center or an even gap center.
Expanding its center reaches at least that palindrome. Since both types
at every position are tried, the global longest cannot be missed.

## Complexity and edge cases

`O(n^2)` worst-case time (for example all equal characters).
Constant scalar state; `O(n)` peak storage including the best string and
temporary slices. The implementation copies each improving candidate, rather
than saving boundaries and slicing once. Total copying remains within `O(n^2)`.
Single characters, repeated characters, even answers, case distinctions,
and tied longest answers work without special cases. Empty input, though
outside the stated constraints, returns an empty string.
Bottom-up interval DP would use `O(n^2)` memory; Manacher's algorithm
gives linear time but adds complexity unnecessary for length 1000.
