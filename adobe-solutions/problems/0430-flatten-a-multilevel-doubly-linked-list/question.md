# 430. Flatten a Multilevel Doubly Linked List

**Medium** | [Actual LeetCode question](https://leetcode.com/problems/flatten-a-multilevel-doubly-linked-list/description/)

**Original paraphrase**, verified through signed-in Copilot Browser on
December 2, 2026. Follow the link for the full statement and serialization.

## Input and output

`flatten(head) -> Node | None` receives a multilevel doubly linked list.
Each node has `val`, `prev`, `next`, and `child`. Splice each child chain
immediately after its parent, recursively processing descendants before
returning to the parent's original next node (DFS preorder).
Return the original head. Reuse all nodes, maintain forward/backward links,
and set every `child` pointer to `None`.

The argument is a linked structure, not the description's serialized array.
An empty list is allowed; the result then is `None`.

## Constraints

At most 1000 nodes; node values 1..100000. Input represents valid linked lists,
not arbitrary cyclic/shared graphs.

## Original example and boundaries

Top level `4 <-> 9`; node 4 has child `6 <-> 7`; node 6 has child `8`.
The flattened values are `[4,6,8,7,9]`, with every child cleared.
Values need not be unique, so node identity matters.

## Solution and evidence

[Original Python3 solution](solution.py) | [Explanation and dry run](README.md).
Iterative DFS with deferred next pointers: `O(n)` time, `O(d)` auxiliary
space for nesting depth `d` (worst-case `O(n)`).
Local results: [validation.json](../../validation.json); no acceptance claim.
