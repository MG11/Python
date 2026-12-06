class Solution:
    def minOperations(self, nums: list[int], x: int) -> int:
        target = sum(nums) - x
        if target < 0:
            return -1
        longest = 0 if target == 0 else -1
        left, subtotal = 0, 0
        for right, value in enumerate(nums):
            subtotal += value
            while left <= right and subtotal > target:
                subtotal -= nums[left]
                left += 1
            if subtotal == target:
                longest = max(longest, right - left + 1)
        return len(nums) - longest if longest >= 0 else -1
