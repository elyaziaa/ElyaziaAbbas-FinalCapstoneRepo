class Solution:
    def uniquePaths(self, grid):
        m, n = len(grid), len(grid[0])
        MOD = 10**9 + 7
        
        dp = [[0] * n for _ in range(m)]
        dp[0][0] = 1
        
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    continue
                
                if i > 0 and grid[i - 1][j] != 1:
                    dp[i][j] += dp[i - 1][j]
                
                if j > 0 and grid[i][j - 1] != 1:
                    dp[i][j] += dp[i][j - 1]
                
        return dp[-1][-1] % MOD