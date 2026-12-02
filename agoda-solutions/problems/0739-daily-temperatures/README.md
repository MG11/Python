# 739. Daily Temperatures

[Question](question.md) | [Solution](solution.py)

## Approach

Keep unresolved day indices in a stack whose temperatures are nonincreasing.
When today's temperature is strictly warmer than the top day's, pop that day
and store the index difference. Continue until the top is no longer cooler,
then push today. Each popped day is resolved by its first warmer future day.
Unresolved days retain their initialized zero.

## DP state / transition

Not DP. Initialize `stack = []` and `result = [0] * len(temperatures)`.
For day `i`, while `temperatures[stack[-1]] < temperatures[i]`, pop
`position` and set `result[position] = i-position`; finally append `i`.
Equal temperatures remain unresolved because the comparison is strict.

## Dry run

From the question: `temperatures = [73,74,75,71,69,72,76,73]`.
Initially `stack = []`, `result = [0,0,0,0,0,0,0,0]`.
The stack column is after pushing the current day.

| Day / temperature | Popped indices in order | Updates | Stack | Result afterward |
|---|---|---|---|---|
| 0 / 73 | None | None | `[0]` | `[0,0,0,0,0,0,0,0]` |
| 1 / 74 | 0 | `result[0] = 1` | `[1]` | `[1,0,0,0,0,0,0,0]` |
| 2 / 75 | 1 | `result[1] = 1` | `[2]` | `[1,1,0,0,0,0,0,0]` |
| 3 / 71 | None | None | `[2,3]` | `[1,1,0,0,0,0,0,0]` |
| 4 / 69 | None | None | `[2,3,4]` | `[1,1,0,0,0,0,0,0]` |
| 5 / 72 | 4, 3 | `result[4] = 1`, `result[3] = 2` | `[2,5]` | `[1,1,0,2,1,0,0,0]` |
| 6 / 76 | 5, 2 | `result[5] = 1`, `result[2] = 4` | `[6]` | `[1,1,4,2,1,1,0,0]` |
| 7 / 73 | None | None | `[6,7]` | `[1,1,4,2,1,1,0,0]` |

Return `[1,1,4,2,1,1,0,0]`. Days 4 and 3 resolve at day 5,
not day 6 as stated in the preserved source comment.

## Complexity

Time `O(n)` amortized: each index is pushed once and popped at most once.
Auxiliary space `O(n)` for the stack, plus `O(n)` output. The code allocates
the result once and makes no slices or intermediate array copies.

## Edge cases

- The question's `[50,50]` returns `[0,0]`: equality is not warmer.
- Increasing temperatures resolve each preceding day immediately.
- Nonincreasing temperatures remain unresolved and keep zeroes.
- The final day always has answer 0; a single day likewise returns one zero.
- Empty input is excluded by constraints.
