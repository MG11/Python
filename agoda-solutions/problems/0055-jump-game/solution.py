class Solution:
    def canJump(self, nums: List[int]) -> bool:
        lastPosition = len(nums) - 1
        for i in range(len(nums) - 1, 0, -1):
            if(nums[i-1] + i - 1 >= lastPosition):
                lastPosition = i - 1
        return (lastPosition == 0)

"""

[[2, 3, 1, 1, 4]]
  0.  1. 2  3. 4 
   
  l.p. = 4 -> 3 -> 

  i = 4
  1 + 3 >= 4
    lp = 3 
  
  i = 3
  1 + 2 >= 3
  lp = 2

  i = 2 
  3 + 1 >= 2 
  lp = 1 

  i = 1 
  2 + 0 >= 1 
  lp 0 


"""

"""
## Algorithm

This is a backward greedy solution. `lastPosition` is the leftmost index that
must be reachable.

Scan right to left. If position `i - 1` can jump to or beyond
`lastPosition`, move the required position left to `i - 1`.

The input is solvable exactly when `lastPosition` eventually becomes `0`.

## Example

For `[2, 3, 1, 1, 4]`:

1. Start at target `4`.
2. Index `3` can reach `4`, so move target to `3`.
3. Index `2` can reach `3`, move target to `2`.
4. Index `1` can reach `2`, move target to `1`.
5. Index `0` can reach `1`, so return `true`.

## Complexity

- Time: `O(n)`
- Space: `O(1)`

## Dry Run: `[2, 3, 1, 1, 4]`

Initial state: `lastPosition = 4`.

| `i` | Check | Result |
|---|---|---|
| `4` | `nums[3] + 3 >= 4` | `1 + 3 >= 4` -> target becomes `3` |
| `3` | `nums[2] + 2 >= 3` | `1 + 2 >= 3` -> target becomes `2` |
| `2` | `nums[1] + 1 >= 2` | `3 + 1 >= 2` -> target becomes `1` |
| `1` | `nums[0] + 0 >= 1` | `2 + 0 >= 1` -> target becomes `0` |

Final state: `lastPosition == 0`, so the result is `true`.

## Edge Cases

- `[0]` is `true`.
- `[0, 1]` is `false`.
- `[3, 2, 1, 0, 4]` is `false`.
"""