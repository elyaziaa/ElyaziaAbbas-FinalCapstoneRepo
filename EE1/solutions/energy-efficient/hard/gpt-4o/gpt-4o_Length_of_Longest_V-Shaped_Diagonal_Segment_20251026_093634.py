class Solution:
    def solve(self, grid):
        n, m = len(grid), len(grid[0])
        directions = [((1, 1), (1, -1)), ((1, -1), (-1, -1)), ((-1, -1), (-1, 1)), ((-1, 1), (1, 1))]
        
        def in_bounds(x, y):
            return 0 <= x < n and 0 <= y < m
        
        def find_v_shape(x, y, dir1, dir2):
            length = 1
            seq = [1, 2, 0]
            idx = 1
            nx, ny = x + dir1[0], y + dir1[1]
            while in_bounds(nx, ny) and grid[nx][ny] == seq[idx]:
                length += 1
                idx = (idx + 1) % 3
                nx, ny = nx + dir1[0], ny + dir1[1]
            
            if idx != 1:
                return length
            
            nx, ny = nx - dir1[0] + dir2[0], ny - dir1[1] + dir2[1]
            while in_bounds(nx, ny) and grid[nx][ny] == seq[idx]:
                length += 1
                idx = (idx + 1) % 3
                nx, ny = nx + dir2[0], ny + dir2[1]
            
            return length
        
        max_length = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    for dir1, dir2 in directions:
                        max_length = max(max_length, find_v_shape(i, j, dir1, dir2))
        
        return max_length
