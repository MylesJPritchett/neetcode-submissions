class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        lowest = float("inf")

        maxProfit = 0

        for i in range(0, len(prices)):

            profitIfSoldToday = prices[i] - lowest

            maxProfit = max(maxProfit, profitIfSoldToday)

            lowest = min(lowest, prices[i])

        return maxProfit