class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        start, end = 0, len(nums) - 1
        output = []

        while start <= end:
            if abs(nums[start]) >= abs(nums[end]):
                output.append(nums[start]**2)
                start += 1
            else:
                output.append(nums[end]**2)
                end -= 1
        output.reverse()
        return output
