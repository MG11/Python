class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        maxWeight = sum(weights)

        res = float('inf')
        start, end = max(weights), maxWeight

        while start <= end:
            k = (start + end) // 2

            day = 1
            weightSum = 0
            for w in weights:
                weightSum += w

                if weightSum > k:
                    weightSum = w
                    day += 1
                
            if day > days:
                start = k + 1
            else:
                res = min(res, k)
                end = k - 1
        return res

"""
## Problem

Find the minimum ship capacity that delivers every package in order within
`days` days.

## Algorithm

Binary-search the capacity between the largest package and the sum of all
packages.

For each candidate capacity, calculate the required days by accumulating
weights in package order. When one package would exceed capacity, start a new
day.

- Too many days: increase capacity.
- At most `days`: record the capacity and try smaller capacities.

## Complexity

- Time: `O(n log(sum(weights)))`
- Space: `O(1)`

## Dry Run: `weights = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`, `days = 5`

Initial search: `start = 10`, `end = 55`.

| Candidate capacity | Required days | Action |
|---:|---:|---|
| `32` | `4` | `32` works; try smaller |
| `21` | `5` | `21` works; try smaller |
| `15` | `5` | `15` works; try smaller |
| `12` | `8` | Too small; try larger |

One final valid grouping at capacity `15` can be:

1. `[1, 2, 3, 4, 5]`
2. `[6, 7]`
3. `[8]`
4. `[9]`
5. `[10]`

Final result: `15`.

## Edge Cases

- Capacity must hold the largest individual package.
- Package order cannot be changed.
- If every package is on separate days, the result is `max(weights)`.
"""
