class Solution:
    def triangleNumber(self, nums: list[int]) -> int:
        sides = sorted(nums)
        count = 0
        for largest in range(2, len(sides)):
            left, right = 0, largest - 1
            while left < right:
                if sides[left] + sides[right] > sides[largest]:
                    count += right - left
                    right -= 1
                else:
                    left += 1
        return count
