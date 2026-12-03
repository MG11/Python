class Solution:
    def maxDistToClosest(self, seats: list[int]) -> int:
        n = len(seats)
        best = 0
        i = 0
        while i < n:
            if seats[i] == 1:
                i += 1
                continue
            start = i
            while i < n and seats[i] == 0:
                i += 1
            length = i - start
            if start == 0 or i == n:
                distance = length
            else:
                distance = (length + 1) // 2
            best = max(best, distance)
        return best
