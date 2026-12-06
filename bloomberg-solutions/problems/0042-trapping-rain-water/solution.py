class Solution:
    def trap(self, height: List[int]) -> int:
        left = [height[0]]
        right = [height[-1]]
        for i in height[1:]:
            max_l = max(left[-1], i)
            left.append(max_l)
        for i in reversed(height[:-1]):
            max_r = max(right[-1], i)
            right.append(max_r)
        right.reverse()
        water = 0
        for i in range(len(height)):
            water += min(left[i], right[i]) - height[i]
        return water
