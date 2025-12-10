class Solution:
    def countGoodArrays(self, n, m, k):
        MOD = 10**9 + 7
        
        if k == 0:
            return pow(m, n, MOD)
        
        dp = [[0] * (k + 1) for _ in range(n)]
        for i in range(1, m + 1):
            dp[0][1] = 1
        
        for i in range(1, n):
            for j in range(1, k + 1):
                dp[i][j] = (dp[i - 1][j] * m) % MOD
                dp[i][j] = (dp[i][j] + dp[i - 1][j - 1] * (m - 1)) % MOD
        
        return dp[n - 1][k]