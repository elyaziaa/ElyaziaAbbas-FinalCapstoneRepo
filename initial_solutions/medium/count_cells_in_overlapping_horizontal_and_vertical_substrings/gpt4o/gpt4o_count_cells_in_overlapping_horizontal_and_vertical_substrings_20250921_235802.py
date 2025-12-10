class Solution:
    def countCells(self, grid, pattern):
        m, n = len(grid), len(grid[0])
        p_len = len(pattern)
        
        horizontal_matches = [[False] * n for _ in range(m)]
        vertical_matches = [[False] * n for _ in range(m)]
        
        # Check horizontal substrings
        for i in range(m):
            for j in range(n):
                match = True
                for k in range(p_len):
                    row = (i + (j + k) // n) % m
                    col = (j + k) % n
                    if grid[row][col] != pattern[k]:
                        match = False
                        break
                if match:
                    for k in range(p_len):
                        row = (i + (j + k) // n) % m
                        col = (j + k) % n
                        horizontal_matches[row][col] = True
        
        # Check vertical substrings
        for j in range(n):
            for i in range(m):
                match = True
                for k in range(p_len):
                    col = (j + (i + k) // m) % n
                    row = (i + k) % m
                    if grid[row][col] != pattern[k]:
                        match = False
                        break
                if match:
                    for k in range(p_len):
                        col = (j + (i + k) // m) % n
                        row = (i + k) % m
                        vertical_matches[row][col] = True
        
        # Count cells that are part of both horizontal and vertical matches
        count = 0
        for i in range(m):
            for j in range(n):
                if horizontal_matches[i][j] and vertical_matches[i][j]:
                    count += 1
        
        return count