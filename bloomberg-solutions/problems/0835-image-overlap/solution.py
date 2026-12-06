from collections import Counter

class Solution:
    def largestOverlap(self, img1: list[list[int]], img2: list[list[int]]) -> int:
        first = [(r, c) for r, row in enumerate(img1) for c, value in enumerate(row) if value]
        second = [(r, c) for r, row in enumerate(img2) for c, value in enumerate(row) if value]
        offsets = Counter((r2 - r1, c2 - c1) for r1, c1 in first for r2, c2 in second)
        return max(offsets.values(), default=0)
