# 78. Subsets

[Question](question.md) | [Solution](solution.cpp)

## Approach

The judge entry point is the final class, `Solution`, which uses backtracking.
Save the current subset, then extend it with each remaining element, recurse,
and remove that element before trying the next choice. Increasing indices
generate each subset once for the required distinct inputs.

The source also preserves `Solution1` (recursive expansion with copied answer
vectors) and `Solution2` (exclude/include recursion). Neither is invoked by
`Solution::subsets`; the trace and bounds below describe the active class.

## DP state / transition

Not DP: depth-first enumeration with backtracking.

- `ans` is a member vector, initially empty on a fresh object.
- `subsets` creates local `output = {}` and calls `my_subset(nums, 0, output)`.
- A call's state is `(index, output)`: only indices from `index` onward
  may be added.
- On every call, `ans.push_back(output)` copies the current subset.
- For each `i >= index`, push `nums[i]`, recurse with `i + 1`, then pop it.
- If `index == nums.size()`, the call still saves `output`; its loop is empty.
- Return `ans` by value after the root call finishes.

## Dry run

For `[1,2,3]`, `ans` starts empty. Each "enter" row appends the shown
`output` to `ans`; intermediate rows show the actual undo operations.

| Event | Call index | `output` | New saved subset / saved count |
|---|---:|---|---|
| Enter root | 0 | `[]` | `[]` / 1 |
| Choose 1; enter | 1 | `[1]` | `[1]` / 2 |
| Choose 2; enter | 2 | `[1,2]` | `[1,2]` / 3 |
| Choose 3; enter | 3 | `[1,2,3]` | `[1,2,3]` / 4 |
| Return; pop 3, then return and pop 2 | 1 | `[1]` | No append / 4 |
| Choose 3; enter | 3 | `[1,3]` | `[1,3]` / 5 |
| Return; pop 3, then return and pop 1 | 0 | `[]` | No append / 5 |
| Choose 2; enter | 2 | `[2]` | `[2]` / 6 |
| Choose 3; enter | 3 | `[2,3]` | `[2,3]` / 7 |
| Return; pop 3, then return and pop 2 | 0 | `[]` | No append / 7 |
| Choose 3; enter | 3 | `[3]` | `[3]` / 8 |
| Return; pop 3; finish root | 0 | `[]` | No append / 8 |

Actual returned order:
`[[],[1],[1,2],[1,2,3],[1,3],[2],[2,3],[3]]`.
The question allows any ordering.

## Complexity

Time is `O(n*2^n)` because copying all saved subsets copies
`n*2^(n-1)` elements for nonempty input. Stored output occupies `O(n*2^n)`;
the recursion stack and mutable current subset require `O(n)` auxiliary space.
Returning the member `ans` by value also copies its nested vectors, adding
`O(n*2^n)` time and return storage without changing these output-inclusive bounds.
No suffix slices are made; recursive calls share `nums` and `output` by reference.

## Edge cases

- `[0]` returns `[[],[0]]`; the empty subset is saved at the root.
- The source-comment case `[]` returns `[[]]` on a fresh object, but violates
  `n >= 1`.
- Duplicate input values are excluded; this implementation does not deduplicate.
- `ans` is never cleared. Use a fresh `Solution` per invocation, as the judge
  does; reusing one object appends to previous results.
