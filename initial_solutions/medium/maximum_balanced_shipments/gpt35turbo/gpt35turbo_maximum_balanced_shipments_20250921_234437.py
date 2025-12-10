class Solution:
    def maxBalancedShipments(self, weight):
        n = len(weight)
        if n == 2:
            return 0
        
        dp = [0] * n
        dp[0] = 1 if weight[0] < weight[1] else 0
        
        for i in range(1, n):
            dp[i] = dp[i-1] + 1 if weight[i] < weight[i-1] else dp[i-1]
        
        return dp[-1] - dp[0]