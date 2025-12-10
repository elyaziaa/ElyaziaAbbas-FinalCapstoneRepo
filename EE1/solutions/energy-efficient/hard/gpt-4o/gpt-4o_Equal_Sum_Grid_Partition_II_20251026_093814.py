
class Solution:
    def solve(self, grid):
        m, n = len(grid), len(grid[0])
        
        # Calculate total sum of the grid
        total_sum = sum(sum(row) for row in grid)
        
        # Check horizontal cuts
        row_sum = 0
        for i in range(m - 1):
            row_sum += sum(grid[i])
            if row_sum * 2 == total_sum:
                return True
            if abs(row_sum * 2 - total_sum) <= max(grid[i] + grid[i + 1]):
                return True
        
        # Check vertical cuts
        col_sum = [0] * n
        for j in range(n):
            for i in range(m):
                col_sum[j] += grid[i][j]
        
        left_sum = 0
        for j in range(n - 1):
            left_sum += col_sum[j]
            if left_sum * 2 == total_sum:
                return True
            if abs(left_sum * 2 - total_sum) <= max(col_sum[j], col_sum[j + 1]):
                return True
        
        return False
