from collections import Counter

class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        counts = Counter()
        pairs = 0
        for value in nums:
            pairs += counts[value]
            counts[value] += 1
        return pairs
