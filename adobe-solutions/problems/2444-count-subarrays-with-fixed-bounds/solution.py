from typing import List


class Solution:
    def countSubarrays(self, nums: List[int], minK: int, maxK: int) -> int:
        last_bad = last_min = last_max = -1
        total = 0
        for index, value in enumerate(nums):
            if value < minK or value > maxK:
                last_bad = index
            if value == minK:
                last_min = index
            if value == maxK:
                last_max = index
            total += max(0, min(last_min, last_max) - last_bad)
        return total
