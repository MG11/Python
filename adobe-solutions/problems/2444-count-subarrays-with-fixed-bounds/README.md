# 2444. Count Subarrays With Fixed Bounds

[Question](question.md) | [Solution](solution.py)

## Approach

Count valid intervals by their right endpoint. Track the most recent occurrence
of each required bound and the most recent value outside the permitted range.
This is a sliding-window boundary / last-occurrence scan, not DP.

## State and updates

`last_bad`, `last_min`, and `last_max` start at `-1`. For each position `i`,
update the matching markers. A valid start `s` must satisfy
`last_bad < s <= min(last_min, last_max)`.
Add `max(0, min(last_min, last_max) - last_bad)` to `total`.

## Dry run

`nums=[2,4,2,6]`, `minK=2`, `maxK=4`.

| i | Value | last_bad | last_min | last_max | Added | Total |
|---|---|---|---|---|---|---|
| 0 | 2 | -1 | 0 | -1 | 0 | 0 |
| 1 | 4 | -1 | 0 | 1 | 1 | 1 |
| 2 | 2 | -1 | 2 | 1 | 2 | 3 |
| 3 | 6 | 3 | 2 | 1 | 0 | 3 |

## Why it works

Starting after `last_bad` excludes every illegal value. Starting no later
than both last-bound positions includes both bounds. These conditions are
necessary and sufficient, so the formula counts all and only valid intervals
ending at `i`. Each interval has one right endpoint and is counted once.

## Complexity and edge cases

`O(n)` time and `O(1)` auxiliary space. Equal bounds update both markers,
correctly counting every interval inside a run of that value. A missing bound
or reversed bounds yields zero. The answer can exceed 32-bit range:
100000 identical valid values produce `5000050000`; Python integers handle it.
A brute-force min/max scan is useful only as a small-input test oracle.
