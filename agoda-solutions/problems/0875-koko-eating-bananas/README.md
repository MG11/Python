# 875. Koko Eating Bananas

[Question](question.md) | [Solution](solution.py)

## Approach

Binary-search the smallest feasible eating speed. At speed `k`, a pile of
size `p` takes `ceil(p / k)` hours because an hour cannot be shared between
piles. Sum those hours. Feasibility is monotone: increasing speed cannot
increase the required hours.

## DP state / transition

This is not DP. The answer remains in the inclusive range `[start, end]`,
initialized to `[1, max(piles)]`. The upper bound works because the constraints
guarantee `h >= len(piles)`.

For `mid = (start + end) // 2`, compute
`hours = sum(ceil(pile / mid) for pile in piles)`:

- If `hours <= h`, keep `mid` as a candidate by setting `end = mid`.
- Otherwise, discard `mid` and smaller speeds with `start = mid + 1`.

Stop when `start == end` and return `start`. The source uses
`math.ceil(pile / mid)` and relies on the judge/local harness to supply `math`.

## Dry run

Use the question example `piles = [3, 6, 7, 11]`, `h = 8`.
Initialize `start = 1`, `end = 11`.

| Range before | `mid` | Hours per pile | Total hours | Update | Range after |
|---|---|---|---|---|---|
| `[1, 11]` | `6` | `[1, 1, 2, 2]` | `6 <= 8` | `end = 6` | `[1, 6]` |
| `[1, 6]` | `3` | `[1, 2, 3, 4]` | `10 > 8` | `start = 4` | `[4, 6]` |
| `[4, 6]` | `5` | `[1, 2, 2, 3]` | `8 <= 8` | `end = 5` | `[4, 5]` |
| `[4, 5]` | `4` | `[1, 2, 2, 3]` | `8 <= 8` | `end = 4` | `[4, 4]` |

Return `4`. Speed `3` fails and speed `4` succeeds.

## Complexity

For `n` piles and maximum pile size `M`, time is
`O(n * (1 + log M))`, commonly written `O(n log M)`.
Each feasibility check scans every pile. Auxiliary space is `O(1)`.

## Edge cases

- If `h` equals the pile count, every pile must finish in one hour, so the
  answer is `max(piles)`.
- `[1000000000]`, `h = 1000000000` returns `1`.
- A partial final hour for a pile still counts as a full hour.
- Empty piles input and `h < len(piles)` are excluded by the constraints.
