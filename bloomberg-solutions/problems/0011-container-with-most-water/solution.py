class Solution:
    def maxArea(self, height: List[int]) -> int:
        maxWater = 0
        start, end = 0, len(height) - 1

        while start <= end:
            water = (end - start)*min(height[start], height[end])
            maxWater = max(water, maxWater)
            if height[start] < height[end]:
                start += 1
            else:
                end -= 1
        return maxWater
