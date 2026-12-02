# 21. Merge Two Sorted Lists

**Easy** | [Actual LeetCode question](https://leetcode.com/problems/merge-two-sorted-lists/description/)

**Original paraphrase**, verified through signed-in Copilot Browser on
December 2, 2026. Follow the link for the full statement.

## Input and output

`mergeTwoLists(list1, list2) -> ListNode | None` receives heads of two
nondecreasing singly linked lists. Rearrange the existing nodes into one
nondecreasing chain and return its head. Include every original node;
do not replace the input nodes with newly allocated value copies.
Either or both lists may be empty.

## Constraints

The stated node-count range is 0..50 for the two input lists.
Node values are -100..100. Inputs are sorted linked lists.

## Original example and boundaries

`[-3,2,8]` and `[-3,4]` produce `[-3,-3,2,4,8]`.
`[]` and `[5]` return the existing node containing 5.
Repeated and negative values must be preserved.

## Solution and evidence

[Preserved user-accepted Python3 solution](solution.py) |
[Explanation and dry run](README.md).
[Accepted submission](https://leetcode.com/problems/merge-two-sorted-lists/submissions/1846062273/),
displayed `Dec 03, 2025 21:50` (timezone unspecified), **208/208 testcases passed**.
Retrieved through authorized Copilot Browser on December 2, 2026.
Only rendered line numbers and trailing whitespace were removed.
The judge supplies `Optional` and `ListNode`; so does the local validator.

Iterative pointer merge: `O(m+n)` time, `O(1)` auxiliary space.
Local results: [validation.json](../../validation.json); separate from acceptance.
