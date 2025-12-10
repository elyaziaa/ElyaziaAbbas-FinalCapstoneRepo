class Solution:
    def minCost(self, grid, k: int):
        m, n = len(grid), len(grid[0])
        dp = [[float('inf')] * n for _ in range(m)]
        dp[0][0] = 0
        
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        
        for _ in range(k + 1):
            for i in range(m):
                for j in range(n):
                    for dx, dy in directions:
                        x, y = i + dx, j + dy
                        if 0 <= x < m and 0 <= y < n:
                            cost = dp[i][j] + (0 if grid[x][y] <= grid[i][j] else grid[x][y])
                            dp[x][y] = min(dp[x][y], cost)
        
        return dp[m - 1][n - 1]