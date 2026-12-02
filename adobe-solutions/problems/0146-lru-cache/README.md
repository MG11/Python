# 146. LRU Cache

[Question](question.md) | [Solution](solution.py)

## Approach

Keep values and usage order in an `OrderedDict`. The first entry is least
recently used and the last is most recently used. This standard-library
container supplies the hash lookup and linked-order operations that a manual
hash map plus doubly linked list would implement.

## State and updates

`cache` maps keys to values in LRU-to-MRU order. `get` returns `-1` for an
absent key without changing the order; otherwise it moves the key to the end.
`put` assigns the value and moves that key to the end, then removes the first
entry if capacity was exceeded. Updating an existing key does not grow the map.

## Dry run

Capacity 2; entries below are shown LRU first.

| Operation | Entries afterward | Result |
|---|---|---|
| `put(7,70)` | `[(7,70)]` | `None` |
| `put(8,80)` | `[(7,70),(8,80)]` | `None` |
| `get(7)` | `[(8,80),(7,70)]` | `70` |
| `put(9,90)` | `[(7,70),(9,90)]` | `None`; evict 8 |
| `get(8)` | `[(7,70),(9,90)]` | `-1` |
| `put(7,0)` | `[(9,90),(7,0)]` | `None` |
| `get(7)` | `[(9,90),(7,0)]` | `0` |

## Why it works

Initially the usage order is empty. Every successful access moves exactly its
key behind all less recently used keys. Thus the first entry is always the
correct victim. A single removal restores the capacity invariant after insertion.

## Complexity and edge cases

Average `O(1)` time per read/write, `O(C)` space for capacity `C`.
A dictionary membership test distinguishes a missing key from a stored zero.
Capacity 1 still follows the same eviction rule; capacity 0 is outside the
contract. A manual hash map and linked list is the alternative if built-in
ordered containers are disallowed by an interviewer.
