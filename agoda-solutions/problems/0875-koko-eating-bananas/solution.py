class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        start, end = 1, max(piles)

        while start < end:
            mid = (start + end)//2

            hours = 0
            for pile in piles:
                hours += math.ceil(pile/mid)
            
            if hours <= h:
                end = mid
            else:
                start = mid + 1
        
        return start

"""
## Problem

Find the minimum eating speed that lets Koko finish all piles in `h` hours.

## Algorithm

The answer is monotonic: if a speed works, every faster speed works.
Binary-search the speed from `1` to `max(piles)`.

For a candidate speed, calculate the required hours using
`ceil(pile / speed)`.

- Too many hours: increase the speed.
- Enough hours: try a smaller speed.

## Complexity

- Time: `O(n log(max(pile)))`
- Space: `O(1)`

## Dry Run: `piles = [3, 6, 7, 11]`, `h = 8`

Initial search: `start = 1`, `end = 11`.

| Candidate speed | Hours needed | Comparison | Search action |
|---:|---:|---|---|
| `6` | `1+1+2+2=6` | `6 <= 8` | Try smaller: `end = 6` |
| `3` | `1+2+3+4=10` | `10 > 8` | Try larger: `start = 4` |
| `4` | `1+2+2+3=8` | `8 <= 8` | Try smaller: `end = 4` |
| `4` | `start == end` | Stop | Minimum speed found |

Final result: `4`.

## Example

For `[3, 6, 7, 11]` and `h = 8`, the minimum speed is `4`.

## Edge Cases

- Speed `max(piles)` always works.
- `h` is assumed to be at least the number of piles.
"""
