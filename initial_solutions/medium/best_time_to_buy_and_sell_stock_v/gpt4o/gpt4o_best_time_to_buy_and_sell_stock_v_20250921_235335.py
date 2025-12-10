class Solution:
    def maximumProfit(self, prices, k):
        n = len(prices)
        if n == 0 or k == 0:
            return 0
        
        # If k is greater than n/2, we can perform as many transactions as we want
        if k >= n // 2:
            max_profit = 0
            for i in range(1, n):
                if prices[i] > prices[i - 1]:
                    max_profit += prices[i] - prices[i - 1]
            return max_profit
        
        # Initialize dp arrays
        dp = [[0] * n for _ in range(k + 1)]
        
        for t in range(1, k + 1):
            max_diff = -prices[0]
            for d in range(1, n):
                dp[t][d] = max(dp[t][d - 1], prices[d] + max_diff)
                max_diff = max(max_diff, dp[t - 1][d] - prices[d])
        
        return dp[k][n - 1]