class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        small = prices[0]
        profit = 0
        for i in range(1,len(prices)):
            if prices[i] < small:
                small = prices[i]
            else:
                current_profit = prices[i] - small
                profit = max(profit, current_profit)
        return profit
        