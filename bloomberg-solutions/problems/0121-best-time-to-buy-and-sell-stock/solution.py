# traverse the prices list and keep track of maxprofit and minPrice.
# minPrice will be the one where we buy stock and if the current num is not minPrice, we try to sell
# stock, if this is greater than maxProfit, we update maxProfit.
# T: O(n), S: O(n)

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minPrice = 10**5
        maxProfit = 0

        for price in prices:
            if price < minPrice:
                minPrice = price
            elif price - minPrice > maxProfit:
                maxProfit = price - minPrice
        return maxProfit
