class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        row = len(obstacleGrid)
        col = len(obstacleGrid[0])
        
        dp = [0 for i in range(col+1)]
        dp[1] = 1 if not obstacleGrid[0][0] else 0
    
        print(dp)
        for r in range(row):
            for c in range(col):
                if(not obstacleGrid[r][c]):
                    dp[c+1] += dp[c]
                else:
                    dp[c+1] = 0
        return dp[col]

"""
## Problem

Count paths from the top-left to bottom-right while moving only right or down
and avoiding obstacles.

## Algorithm

Use a one-row dynamic-programming array. `dp[c + 1]` stores the number of ways
to reach the current row at column `c`.

At the start, `dp[1]` is `1` if the start cell is open. For each open cell,
add the value from the left: `dp[c]`. For an obstacle, set `dp[c + 1] = 0`.
When moving to the next row, the existing column values represent paths from
the previous row.

## Complexity

- Time: `O(rows * columns)`
- Space: `O(columns)`

## Dry Run: `[[0, 0, 0], [0, 1, 0], [0, 0, 0]]`

Initial state: `dp[1] = 1` because the start is open.

| Row / column | DP action | Current path count |
|---|---:|---|
| Row 0, column 0 | Start is open; combine left | `dp[1] = 1` |
| Row 0, columns 1-2 | Propagate rightward | Row 0: `[1, 1, 1]` |
| Row 1, column 0 | Add paths from above | `dp[1] = 1` |
| Row 1, column 1 | Obstacle | `dp[2] = 0` |
| Row 1, column 2 | Add previous left and above | `dp[3] = 1` |
| Row 2, column 0 | Add paths from above | `dp[1] = 1` |
| Row 2, column 1 | Add left and above | `dp[2] = 1` |
| Row 2, column 2 | Add left and above | `dp[3] = 2` |

Final result: `dp[col] = 2`.

## Edge Cases

- An obstacle at the start returns `0`.
- A full bottom or right boundary of obstacles blocks paths.
- An empty value grid is invalid because the problem expects at least one cell.
"""

