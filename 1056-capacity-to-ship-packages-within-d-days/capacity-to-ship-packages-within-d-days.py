class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        maxWeight = sum(weights)

        res = float('inf')
        start, end = max(weights), maxWeight

        while start <= end:
            k = (start + end) // 2

            day = 1
            weightSum = 0
            for w in weights:
                weightSum += w

                if weightSum > k:
                    weightSum = w
                    day += 1
                
            if day > days:
                start = k + 1
            else:
                res = min(res, k)
                end = k - 1
        return res