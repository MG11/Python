class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack = []
        greater = {}
        for value in nums2:
            while stack and stack[-1] < value:
                greater[stack.pop()] = value
            stack.append(value)
        return [greater.get(value, -1) for value in nums1]
