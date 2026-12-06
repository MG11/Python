class Solution:
    def maxSubarray(self, nums: list[int]) -> int:
        limit = 500
        latest, second_latest = [-1] * (limit + 1), [-1] * (limit + 1)
        left, longest = 0, 0
        for right, value in enumerate(nums):
            # The new value can be either the sum or an addend of a forbidden triple.
            for a in range(1, value // 2 + 1):
                b = value - a
                pair_start = second_latest[a] if a == b else min(latest[a], latest[b])
                left = max(left, pair_start + 1)
            for a in range(1, limit - value + 1):
                pair_start = min(latest[a], latest[a + value])
                left = max(left, pair_start + 1)
            second_latest[value], latest[value] = latest[value], right
            longest = max(longest, right - left + 1)
        return longest
