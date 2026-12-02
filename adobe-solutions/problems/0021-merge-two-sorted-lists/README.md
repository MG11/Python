# 21. Merge Two Sorted Lists

[Question](question.md) | [Solution](solution.py)

## Approach

Repeatedly splice the smaller current head onto the output tail. Once one
list runs out, attach the other suffix directly. A dummy node simplifies
initial linking; it is not part of the returned list.

## State and updates

`tail` ends the merged prefix. `list1` and `list2` point to the unmerged
suffixes. Attach the smaller node, advance only that input pointer, and
advance `tail`. On equal values, choose list1 first. Finally connect
`tail.next` to the remaining suffix and return `dummy.next`.

## Dry run

Inputs A=`[-3,2,8]`, B=`[-3,4]`.

| Heads before choice | Chosen node | Output prefix |
|---|---|---|
| A:-3, B:-3 | A:-3 | `[-3]` |
| A:2, B:-3 | B:-3 | `[-3,-3]` |
| A:2, B:4 | A:2 | `[-3,-3,2]` |
| A:8, B:4 | B:4 | `[-3,-3,2,4]` |
| A:8, B:empty | Attach A suffix | `[-3,-3,2,4,8]` |

## Why it works

Both suffixes are sorted, so their smaller head is the smallest remaining
element. Appending it preserves sorted order. Advancing exactly one head
consumes each input node once. The final suffix is already sorted and at
least as large as the prefix tail.

## Complexity and edge cases

`O(m+n)` worst-case time, `O(1)` auxiliary space. Empty lists require no
special loop; duplicates and negative numbers work normally. Inputs are
assumed disjoint, acyclic lists as in the judge, not intersecting chains.
Tests compare node identities as well as values. A recursive merge is
shorter but uses up to `O(m+n)` call-stack space.
