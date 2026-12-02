# 146. LRU Cache

**Medium** | [Actual LeetCode question](https://leetcode.com/problems/lru-cache/description/)

**Original paraphrase**, verified against the signed-in description through
Copilot Browser on December 2, 2026. Follow the link for the full statement.

## Input and output

Implement `LRUCache(capacity)`, `get(key) -> int`, and
`put(key, value) -> None`. A missing key returns `-1`. A successful read or
write makes that key the most recently used. Updating a key replaces its value.
Inserting beyond capacity removes the least recently used entry.
Both methods must take average `O(1)` time.

## Constraints

Capacity is 1..3000; keys 0..10000; values 0..100000.
There are at most 200000 total `get` and `put` calls.

## Original example and boundaries

With capacity 2: `put(7,70)`, `put(8,80)`, `get(7) -> 70`,
`put(9,90)`, `get(8) -> -1`. Reading 7 protected it from eviction.
Check updates, capacity 1, missing reads, and stored value 0.

## Solution and evidence

[Preserved user-accepted Python3 solution](solution.py) |
[Explanation and dry run](README.md).
[Accepted submission](https://leetcode.com/problems/lru-cache/submissions/2122828214/),
displayed `Aug 28, 2026 17:02` (timezone unspecified), **23/23 testcases passed**.
Retrieved through authorized Copilot Browser on December 2, 2026.
Only rendered line numbers and trailing whitespace were removed.

Uses a hash map plus doubly linked list; average `O(1)` per operation and
`O(capacity)` space. Local checks and source-fidelity results:
[validation.json](../../validation.json). Historical acceptance is separate evidence.
