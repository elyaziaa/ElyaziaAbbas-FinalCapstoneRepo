class Solution:
    def solve(self, grid):
        MOD = 10**9 + 7
        m, n = len(grid), len(grid[0])
        
        dp = [[0] * n for _ in range(m)]
        dp[0][0] = 1
        
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    dp[i][j] = 0
                else:
                    if i > 0:
                        dp[i][j] += dp[i-1][j]
                    if j > 0:
                        dp[i][j] += dp[i][j-1]
                    dp[i][j] %= MOD
        
        return dp[-1][-1]