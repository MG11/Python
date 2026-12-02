# 430. Flatten a Multilevel Doubly Linked List

[Question](question.md) | [Solution](solution.py)

## Approach

Use **iterative DFS**. When descending to a child, save the original next node
on a stack. On reaching a chain's end, resume the most recently deferred next
node. This avoids recursion limits on deeply nested input.

## State and updates

`current` is the next node to process and `deferred` stores pending sibling
continuations. If a child exists, push `current.next` when present, attach the
child as `next`, repair its `prev`, and clear `child`. Otherwise, at an end,
pop and attach a continuation, repairing its `prev`. Advance through `next`.
No new list nodes are allocated.

## Dry run

Top level `4 <-> 9`, child of 4 is `6 <-> 7`, child of 6 is `8`.
Stack is shown bottom to top.

| Current | Action | Deferred | Traversal prefix |
|---|---|---|---|
| 4 | Save 9; attach 6; clear child | `[9]` | `[4]` |
| 6 | Save 7; attach 8; clear child | `[9,7]` | `[4,6]` |
| 8 | End: pop and attach 7 | `[9]` | `[4,6,8]` |
| 7 | End: pop and attach 9 | `[]` | `[4,6,8,7]` |
| 9 | End with empty stack | `[]` | `[4,6,8,7,9]` |

Final forward links are `4 -> 6 -> 8 -> 7 -> 9`; reverse links traverse the
same nodes in reverse. The original head remains unchanged.

## Why it works

A saved continuation is resumed only after the entire child subtree finishes.
LIFO order ensures nested children finish before outer siblings. Every new
forward edge receives the corresponding backward edge; every encountered
child edge is removed. Thus DFS order, node identity, and doubly linked
structure are preserved.

## Complexity and edge cases

`O(n)` time, `O(d)` stack space, at most `O(n)`. Empty input returns `None`;
a flat chain is unchanged; a child on a tail needs no deferred sibling.
Duplicate values remain separate nodes. Tests check identity, all child
pointers, cycle absence, and reverse traversal, not only output values.
