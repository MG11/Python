class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        combined = 0
        for value in nums:
            combined ^= value
        distinguishing_bit = combined & -combined
        first = 0
        for value in nums:
            if value & distinguishing_bit:
                first ^= value
        return [first, combined ^ first]
