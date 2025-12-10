class Solution:
    def countIslands(self, grid, k):
        def dfs(i, j):
            if 0 <= i < len(grid) and 0 <= j < len(grid[0]) and grid[i][j] > 0:
                total = grid[i][j]
                grid[i][j] = 0
                total += sum(dfs(x, y) for x, y in [(i+1, j), (i-1, j), (i, j+1), (i, j-1)])
                return total
            return 0
        
        islands = 0
        for i in range(len(grid)):
            for j in range(len(grid[0]):
                island_value = dfs(i, j)
                if island_value % k == 0:
                    islands += 1
        
        return islands