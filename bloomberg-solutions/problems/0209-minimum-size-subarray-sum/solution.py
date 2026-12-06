class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        startindex = 0
        currentSum = 0
        minlength = 1000000
        for i in range(len(nums)):
            currentSum += nums[i]
            while(currentSum >= target):
                minlength = min(minlength, i - startindex+1)
                currentSum -= nums[startindex]
                startindex += 1
            
        return minlength if minlength != 1000000 else 0
