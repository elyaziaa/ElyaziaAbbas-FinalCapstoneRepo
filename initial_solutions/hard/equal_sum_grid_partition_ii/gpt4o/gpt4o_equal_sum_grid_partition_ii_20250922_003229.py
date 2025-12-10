class Solution:
    def canPartitionGrid(self, grid):
        m, n = len(grid), len(grid[0])
        
        # Calculate total sum of the grid
        total_sum = sum(sum(row) for row in grid)
        
        # Check horizontal cuts
        top_sum = 0
        for i in range(m - 1):
            top_sum += sum(grid[i])
            bottom_sum = total_sum - top_sum
            if top_sum == bottom_sum:
                return True
            # Check if we can discount one cell to make the sums equal
            diff = abs(top_sum - bottom_sum)
            for j in range(n):
                if grid[i][j] == diff or grid[i+1][j] == diff:
                    return True
        
        # Check vertical cuts
        left_sum = 0
        for j in range(n - 1):
            left_sum += sum(grid[i][j] for i in range(m))
            right_sum = total_sum - left_sum
            if left_sum == right_sum:
                return True
            # Check if we can discount one cell to make the sums equal
            diff = abs(left_sum - right_sum)
            for i in range(m):
                if grid[i][j] == diff or grid[i][j+1] == diff:
                    return True
        
        return False