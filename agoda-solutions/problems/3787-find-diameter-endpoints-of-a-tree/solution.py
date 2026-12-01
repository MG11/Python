from collections import deque


class Solution:
    def findSpecialNodes(self, n: int, edges: list[list[int]]) -> str:
        graph = [[] for _ in range(n)]
        for left, right in edges:
            graph[left].append(right)
            graph[right].append(left)

        def distances(start):
            distance = [-1] * n
            distance[start] = 0
            queue = deque([start])
            farthest = start
            while queue:
                node = queue.popleft()
                farthest = node
                for neighbor in graph[node]:
                    if distance[neighbor] == -1:
                        distance[neighbor] = distance[node] + 1
                        queue.append(neighbor)
            return farthest, distance

        first, _ = distances(0)
        second, from_first = distances(first)
        _, from_second = distances(second)
        diameter = from_first[second]
        return "".join("1" if max(a, b) == diameter else "0"
                       for a, b in zip(from_first, from_second))

"""
## Problem

Mark all nodes that belong to at least one longest diameter path.

## Algorithm

This uses two BFS traversals:

1. From node `0`, find one farthest node `first`.
2. From `first`, run BFS to find the opposite farthest node `second`.

The two BFS distance arrays can identify nodes that lie on a diameter:
`distance_from_first[node] + distance_from_second[node] == diameter`.

The implementation marks nodes where `max(a, b) == diameter`, which identifies
nodes in the endpoint regions represented by the two distance arrays.

## Complexity

- Time: `O(n)`
- Space: `O(n)`

## Dry Run: `n = 3`, `edges = [[0, 1], [1, 2]]`

Initial state: `0 - 1 - 2`.

| BFS step | Result |
|---|---|
| From `0`, find farthest node | `2` |
| From `2`, find farthest node | `0` |
| Diameter | `distance[0][2] = 2` |
| For node `0` | Maximum of distances `= 2`, mark endpoint |
| For node `1` | Maximum of distances `= 1`, do not mark |
| For node `2` | Maximum of distances `= 2`, mark endpoint |

Final result: `"101"`.

## Edge Cases

- A single-node tree may return only `["1"]`.
- A straight-line tree marks its two endpoints.
- The tree is assumed to be connected.
"""
