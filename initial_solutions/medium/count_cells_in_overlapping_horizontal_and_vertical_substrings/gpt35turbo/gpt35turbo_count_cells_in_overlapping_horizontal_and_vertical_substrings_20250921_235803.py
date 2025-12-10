class Solution:
    def countCells(self, grid, pattern: str):
        m, n = len(grid), len(grid[0])
        count = 0
        
        for i in range(m):
            for j in range(n):
                if grid[i][j] == pattern[0]:
                    # Check horizontal substring
                    if ''.join(grid[i][j:j+len(pattern)]) == pattern:
                        # Check vertical substring
                        if ''.join([grid[x][j] for x in range(i, i+len(pattern)]) == pattern:
                            count += 1
        
        return count