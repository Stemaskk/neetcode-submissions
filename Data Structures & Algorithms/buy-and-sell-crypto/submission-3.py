class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        result = 0

        start = prices[0]
        for i in range(len(prices)):
            start = min(start, prices[i])
            result = max(result, prices[i] - start)

        return result