class Solution:
    def eliminateMaximum(self, dist: List[int], speed: List[int]) -> int:
        time = sorted([dist[i]/speed[i] for i in range(len(dist))])
        
        counter = 0
        for i in range(len(dist)):
            if time[i] > i:
                counter += 1
            else:
                return counter
        return counter

"""
## Problem

Find how many monsters can be eliminated before one reaches the city.

## Algorithm

A monster starting `dist` units away at speed `speed` arrives in
`dist / speed` minutes.

Sort arrival times. At minute `i`, the weapon eliminates one monster. Allow
success while `arrival_time[i] > i`; a monster with arrival equal to or before
its turn has already reached the city.

## Complexity

- Time: `O(n log n)`
- Space: `O(n)`

## Dry Run: `dist = [1, 3, 4]`, `speed = [1, 1, 1]`

Arrival times:

| Monster | `dist / speed` | Sorted arrival |
|---:|---:|---:|
| `0` | `1 / 1 = 1` | `1` |
| `1` | `3 / 1 = 3` | `3` |
| `2` | `4 / 1 = 4` | `4` |

| Minute `i` | Arrival time | Arrival > `i`? | Eliminated |
|---:|---:|---|---:|
| `0` | `1` | Yes | `1` |
| `1` | `3` | Yes | `2` |
| `2` | `4` | Yes | `3` |

Final result: `3`.

## Example

If arrival times are `[1.0, 2.0, 3.0]`, all three are eliminated.

## Edge Cases

- Zero or negative distance is not valid under the normal problem constraints.
- Equal arrival times are processed in sorted order.
"""
