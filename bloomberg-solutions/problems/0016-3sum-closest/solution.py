class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        values = sorted(nums)
        closest = sum(values[:3])
        for i in range(len(values) - 2):
            left, right = i + 1, len(values) - 1
            while left < right:
                total = values[i] + values[left] + values[right]
                if abs(total - target) < abs(closest - target):
                    closest = total
                if total == target:
                    return total
                if total < target:
                    left += 1
                else:
                    right -= 1
        return closest
