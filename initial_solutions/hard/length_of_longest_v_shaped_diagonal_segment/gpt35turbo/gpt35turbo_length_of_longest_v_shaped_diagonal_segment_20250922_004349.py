class Solution:
    def lenOfVDiagonal(self, grid):
        n = len(grid)
        m = len(grid[0])
        
        def check_diagonal(i, j):
            directions = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
            max_len = 0
            
            for dx, dy in directions:
                x, y = i, j
                count = 0
                
                while 0 <= x < n and 0 <= y < m:
                    if grid[x][y] == 1:
                        count += 1
                    elif grid[x][y] == 2 and count % 2 == 1:
                        count += 1
                    else:
                        break
                    
                    max_len = max(max_len, count)
                    x += dx
                    y += dy
                
            return max_len
        
        max_len = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    max_len = max(max_len, check_diagonal(i, j))
        
        return max_len