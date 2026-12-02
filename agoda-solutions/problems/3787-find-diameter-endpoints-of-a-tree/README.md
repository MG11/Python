# 3787. Find Diameter Endpoints of a Tree

[Question](question.md) | [Solution](solution.py)

## Approach

Build an undirected adjacency list and perform three BFS traversals:

1. From node `0`, find a farthest node `first`, a diameter endpoint.
2. From `first`, find a farthest node `second` and keep `from_first`.
3. From `second`, keep `from_second`.

Let `D = from_first[second]`. In a tree, the farthest distance from any node
`v` is `max(from_first[v], from_second[v])`. Therefore, `v` is an endpoint
of some diameter exactly when that maximum equals `D`.

This marks **endpoints**, not all nodes along a diameter, and can mark more
than the two endpoints found by the searches.

## DP state / transition

This is not DP. Each BFS initializes all distances to `-1`, sets its start
distance to `0`, and places the start node in a queue.

For an unvisited neighbor:

```text
distance[neighbor] = distance[node] + 1
enqueue neighbor
```

The last node removed from the BFS queue is a farthest node. For each final
output position, emit `"1"` if `max(a, b) == D`, otherwise `"0"`, using the
two endpoint distance arrays. Return the concatenated string.

## Dry run

Use the question example:

```text
n = 7
edges = [[0,1], [1,2], [2,3], [3,4], [3,5], [1,6]]
```

Queue order below follows the adjacency insertion order in the source.

| BFS start | Dequeue order | Distances at nodes `[0,1,2,3,4,5,6]` | Last/farthest node |
|---|---|---|---|
| `0` | `[0,1,2,6,3,4,5]` | `[0,1,2,3,4,4,2]` | `first = 5` |
| `5` | `[5,3,2,4,1,0,6]` | `[4,3,2,1,2,0,4]` | `second = 6` |
| `6` | `[6,1,0,2,3,4,5]` | `[2,1,2,3,4,4,0]` | `5` |

Now `D = from_first[6] = 4`.

| Node | Distance from `5` | Distance from `6` | Maximum | Output bit |
|---|---|---|---|---|
| `0` | `4` | `2` | `4` | `1` |
| `1` | `3` | `1` | `3` | `0` |
| `2` | `2` | `2` | `2` | `0` |
| `3` | `1` | `3` | `3` | `0` |
| `4` | `2` | `4` | `4` | `1` |
| `5` | `0` | `4` | `4` | `1` |
| `6` | `4` | `0` | `4` | `1` |

Return `"1000111"`. For instance, nodes `0` and `4` are also diameter
endpoints even though the chosen pair was `5`, `6`.

## Complexity

For `n` nodes, the tree has `n - 1` edges. Building the graph and each BFS
cost `O(n)`, so total time is `O(n)`. Auxiliary space is `O(n)` for adjacency,
distance arrays, and the BFS queue, with an `O(n)` returned string.

## Edge cases

- Two connected nodes return `"11"`.
- A path of three nodes returns `"101"`; its center is not an endpoint.
- The question's five-node star returns `"01111"`: every leaf, not the
  center, is a diameter endpoint.
- A valid connected tree with `n >= 2` is guaranteed; this is not a general
  graph diameter algorithm.
- Iterative BFS handles a long path without recursive call-stack growth.
