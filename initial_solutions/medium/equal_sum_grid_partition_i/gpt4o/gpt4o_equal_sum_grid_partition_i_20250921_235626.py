class Solution:
    def canPartitionGrid(self, grid):
        m, n = len(grid), len(grid[0])
        
        # Calculate total sum of the grid
        total_sum = sum(sum(row) for row in grid)
        
        # Check for horizontal cut
        current_sum = 0
        for i in range(m - 1):
            current_sum += sum(grid[i])
            if current_sum * 2 == total_sum:
                return True
        
        # Check for vertical cut
        current_sum = 0
        for j in range(n - 1):
            current_sum += sum(grid[i][j] for i in range(m))
            if current_sum * 2 == total_sum:
                return True
        
        return False