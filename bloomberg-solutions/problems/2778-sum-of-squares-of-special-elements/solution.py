class Solution:
    def sumOfSquares(self, nums: list[int]) -> int:
        n = len(nums)
        return sum(value * value for index, value in enumerate(nums, 1) if n % index == 0)
