class Solution:
    def canPartitionGrid(self, grid):
        m, n = len(grid), len(grid[0])
        
        row_sums = [sum(row) for row in grid]
        col_sums = [sum(col) for col in zip(*grid)]
        
        total_sum = sum(row_sums)
        
        for i in range(m):
            for j in range(n):
                if row_sums[i] + col_sums[j] - grid[i][j] == total_sum - grid[i][j]:
                    return True
        
        return False