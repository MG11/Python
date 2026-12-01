# 1011. Capacity To Ship Packages Within D Days

**Difficulty:** Medium. [Original problem](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/).
**Contract below is a paraphrase of the page read in signed-in Chrome.**

## Input and output

Find the smallest ship capacity that delivers every package within days days, preserving input order and not splitting packages.
Entry point: `shipWithinDays`. Inputs are shown in the examples; output is the result unless explicitly in-place.

## Constraints and variants

1 <= days <= len(weights) <= 50000; weights are between 1 and 500.

## Examples and edge cases

- Arguments `[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5]` -> `15`.
- Arguments `[[3, 2, 2, 4, 1, 4], 3]` -> `6`.
- Arguments `[[5, 2, 4], 1]` -> `11`.
- Arguments `[[5, 2, 4], 3]` -> `5`.

## Primary solution

**User accepted; Python3.**
[Accepted submission](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/submissions/2205517439/), displayed date/time `2026-11-29 08:52` (page timezone unspecified); Chrome confirmed **90/90 testcases passed**.
Existing source content is preserved, including comments; rendered line numbers were removed and a final newline added.

Binary-search capacity between the maximum package and total weight. A greedy ordered packing pass counts required days; feasibility is monotone.

O(n log(sum(weights))) time; O(1) auxiliary space.

Source file: [solution.py](solution.py).

## Validation

See the collection's `validation.json` for local results. Historical LeetCode acceptance and local testing are separate evidence.
