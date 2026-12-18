class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        result = 0

        start = prices[0]
        for price in prices:
            start = min(start, price)
            result = max(result, price - start)

        return result