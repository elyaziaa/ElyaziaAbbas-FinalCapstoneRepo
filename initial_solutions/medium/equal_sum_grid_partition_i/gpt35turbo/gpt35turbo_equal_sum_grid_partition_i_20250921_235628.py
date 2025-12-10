class Solution:
    def canPartitionGrid(self, grid):
        total_sum = sum(sum(row) for row in grid)
        if total_sum % 2 != 0:
            return False
        
        target_sum = total_sum // 2
        rows_sum = [0] * len(grid)
        cols_sum = [0] * len(grid[0])
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                rows_sum[i] += grid[i][j]
                cols_sum[j] += grid[i][j]
        
        for i in range(len(grid)):
            if rows_sum[i] == target_sum:
                return True
            for j in range(len(grid[0])):
                if cols_sum[j] == target_sum:
                    return True
        
        return False