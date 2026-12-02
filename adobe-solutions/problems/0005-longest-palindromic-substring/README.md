# 5. Longest Palindromic Substring

[Question](question.md) | [Solution](solution.py)

## Approach

Expand around every odd center `(i,i)` and every even center `(i,i+1)`.
Continue while the two characters match. Keep the start and length of the
longest expansion. This is center expansion, not a DP implementation.

## State and updates

`left` and `right` move one position outward after every match. When expansion
stops, `[left+1, right)` is the maximal palindrome for that center and its
length is `right-left-1`. Replace `best_start` and `best_length` only for a
strict improvement. Slice once at the end; do not copy on every expansion.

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
`c != q`. Final boundaries are `left=0`, `right=4`, yielding `s[1:4]`.

## Why it works

Every palindrome has an odd character center or an even gap center.
Expanding its center reaches at least that palindrome. Since both types
at every position are tried, the global longest cannot be missed.

## Complexity and edge cases

`O(n^2)` worst-case time (for example all equal characters).
`O(1)` auxiliary space; the returned string occupies `O(L)` space.
Single characters, repeated characters, even answers, case distinctions,
and tied longest answers work without special cases. Empty input, though
outside the stated constraints, returns an empty string.
Bottom-up interval DP would use `O(n^2)` memory; Manacher's algorithm
gives linear time but adds complexity unnecessary for length 1000.
