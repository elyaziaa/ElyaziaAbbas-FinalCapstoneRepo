class Solution:
    def countIslands(self, grid, k):
        def dfs(x, y):
            if x < 0 or x >= m or y < 0 or y >= n or grid[x][y] <= 0:
                return 0
            value = grid[x][y]
            grid[x][y] = -1  # Mark as visited
            value += dfs(x + 1, y)
            value += dfs(x - 1, y)
            value += dfs(x, y + 1)
            value += dfs(x, y - 1)
            return value
        
        m, n = len(grid), len(grid[0])
        count = 0
        
        for i in range(m):
            for j in range(n):
                if grid[i][j] > 0:
                    island_value = dfs(i, j)
                    if island_value % k == 0:
                        count += 1
        
        return count