class Solution:
    def maxWeight(self, n, edges, k, t):
        dp = [[-1] * n for _ in range(k + 1)]
        for u, v, w in edges:
            dp[1][v] = max(dp[1][v], w)
        
        for i in range(2, k + 1):
            for u, v, w in edges:
                if dp[i - 1][u] != -1:
                    dp[i][v] = max(dp[i][v], dp[i - 1][u] + w)
        
        result = -1
        for i in range(1, k + 1):
            result = max(result, dp[i][n - 1])
        
        return result if result < t else -1