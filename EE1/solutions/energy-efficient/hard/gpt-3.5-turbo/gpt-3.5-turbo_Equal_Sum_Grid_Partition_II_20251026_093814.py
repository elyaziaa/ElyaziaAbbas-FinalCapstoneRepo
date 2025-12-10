class Solution:
    def solve(self, grid):
        row_sums = [sum(row) for row in grid]
        col_sums = [sum(col) for col in zip(*grid)]
        total_sum = sum(row_sums)
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if row_sums[i] + col_sums[j] - grid[i][j] == total_sum:
                    return True
        
        return False