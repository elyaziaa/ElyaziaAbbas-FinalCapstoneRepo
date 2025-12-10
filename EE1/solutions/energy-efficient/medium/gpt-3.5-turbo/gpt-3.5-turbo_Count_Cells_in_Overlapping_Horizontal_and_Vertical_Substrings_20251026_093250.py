class Solution:
    def countCells(self, grid, pattern):
        m, n = len(grid), len(grid[0])
        pattern_len = len(pattern)
        count = 0
        
        for i in range(m):
            for j in range(n):
                if grid[i][j] == pattern[0]:
                    # Check horizontal substring
                    if j + pattern_len <= n and grid[i][j:j+pattern_len] == pattern:
                        # Check vertical substring
                        vertical_match = True
                        for k in range(pattern_len):
                            if i + pattern_len <= m and grid[i+k][j] != pattern[k]:
                                vertical_match = False
                                break
                        if vertical_match:
                            count += 1
                            
        return count