class Solution:
    def robHelper(self, nums, dp, start):
        if (start >= len(nums)):
            return 0
        if dp[start] != -1:
            return dp[start]

        max1 = nums[start] + self.robHelper(nums, dp, start + 2)
        # ex: [4, 1, 1, 4]
        max2 = max(self.robHelper(nums, dp, start + 1), self.robHelper(nums, dp, start + 2))
        dp[start] = max(max1, max2)
        return dp[start]


    def rob(self, nums: List[int]) -> int:
        dp = [-1]*len(nums)  # (-1 to indicate dp is not filled )
        return self.robHelper(nums, dp, 0)
