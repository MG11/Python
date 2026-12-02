# 560. Subarray Sum Equals K

[Question](question.md) | [Solution](solution.py)

## Approach

Count earlier prefix sums with a dictionary. If the current prefix sum is `sum`,
each earlier prefix equal to `sum-k` forms one nonempty subarray summing to `k`.
Count those prefixes before recording the current prefix so it cannot pair with
itself. Negative values are supported; a positive-only sliding window is not used.

## DP state / transition

Not DP. `data[p]` is the frequency of prefix sum `p` already seen, `sum` is
the running prefix, and `counter` is the answer so far.
Initialize `data = {0:1}`, `sum = counter = 0`; the empty prefix permits
subarrays starting at index 0. For each value, add it to `sum`, add
`data.get(sum-k, 0)` to the answer, then increment `data[sum]`.
The actual code uses truthiness checks; stored frequencies are always positive.

## Dry run

From the question: `nums = [1,1,1]`, `k = 2`.

| Step | `sum` | Lookup `sum-k` | Added | `counter` | `data` after recording |
|---|---:|---|---:|---:|---|
| Initialize | 0 | Not yet | 0 | 0 | `{0:1}` |
| Index 0, value 1 | 1 | -1 absent | 0 | 0 | `{0:1,1:1}` |
| Index 1, value 1 | 2 | 0 occurs once | 1 | 1 | `{0:1,1:1,2:1}` |
| Index 2, value 1 | 3 | 1 occurs once | 1 | 2 | `{0:1,1:1,2:1,3:1}` |

Return `2`: exactly two prefix pairs, for indices 0..1 and 1..2.

For the question's `nums = [0,0,0]`, `k = 0`, repeated prefixes matter:

| Step | `sum` | Frequency read before increment | `counter` | `data` afterward |
|---|---:|---:|---:|---|
| Initialize | 0 | Not yet | 0 | `{0:1}` |
| Index 0 | 0 | 1 | 1 | `{0:2}` |
| Index 1 | 0 | 2 | 3 | `{0:3}` |
| Index 2 | 0 | 3 | 6 | `{0:4}` |

Return `6`. This corrects the misleading zero-case and prefix-pair statements
in the preserved source comments.

## Complexity

Expected time `O(n)` with average constant-time dictionary operations;
auxiliary space `O(n)` for up to `n+1` distinct prefixes. No slices or copies.

## Edge cases

- Zeroes can create many equal prefixes; frequencies, not just membership,
  must be retained.
- Negative numbers work; the question's `[1,-1,0]`, `k = 0`, returns 3.
- If no earlier matching prefix exists, add nothing.
- Empty input is excluded by constraints.
- The source shadows the built-in `sum` with a local integer and uses
  `List[int]` without an import; a standalone runner must supply `List`.
