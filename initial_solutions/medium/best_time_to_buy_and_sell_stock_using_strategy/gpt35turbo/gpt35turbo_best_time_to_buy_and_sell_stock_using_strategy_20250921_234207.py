class Solution:
    def maxProfit(self, prices, strategy, k: int):
        max_profit = 0
        n = len(prices)
        
        for i in range(n):
            profit = strategy[i] * prices[i]
            max_profit = max(max_profit, profit)
        
        return max_profit