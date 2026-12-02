# 146. LRU Cache

[Question](question.md) | [Solution](solution.py)

## Approach

The preserved accepted implementation uses a hash map `data` for key-to-node
lookup and a doubly linked list for usage order. Sentinel `head` and `tail`
avoid special cases at either end. `head.next` is most recently used;
`tail.prev` is least recently used.

## State and updates

`moveFront(node)` detaches any existing links and inserts the node immediately
after `head`. A successful `get` calls it and returns `node.val`.
`put` updates an existing node or allocates one; if insertion would exceed
capacity, `deleteLast()` removes `tail.prev` from both the list and map.
Finally `put` moves its node to the front. A missing `get` returns `-1`.

## Dry run

Capacity 2; entries below are shown in logical LRU-to-MRU order, the reverse
of traversal from `head.next`.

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

Initially the usage list is empty. Every successful access places its node
ahead of all less recently accessed nodes. Therefore `tail.prev` is always
the correct victim, and deleting it from both structures preserves membership
consistency and the capacity bound.

## Complexity and edge cases

Average `O(1)` time per read/write, `O(C)` space for capacity `C`.
Dictionary values are node objects, so the source's truthiness checks do not
mistake a stored value zero for a missing key.
Capacity 1 still follows the same eviction rule; capacity 0 is outside the
contract. `OrderedDict` would simplify this design, but the user's manual
implementation is preserved instead. See [question provenance](question.md)
for the accepted submission and capture details.
