class Solution:
    def lenOfVDiagonal(self, grid):
        n, m = len(grid), len(grid[0])
        directions = [((1, 1), (1, -1)), ((1, -1), (-1, -1)), ((-1, -1), (-1, 1)), ((-1, 1), (1, 1))]
        
        def is_valid(x, y):
            return 0 <= x < n and 0 <= y < m
        
        def get_length(x, y, dir1, dir2):
            length = 0
            seq = [1, 2, 0]
            idx = 0
            while is_valid(x, y) and grid[x][y] == seq[idx % 3]:
                length += 1
                x, y = x + dir1[0], y + dir1[1]
                idx += 1
            if length > 0:
                x, y = x - dir1[0], y - dir1[1]
                idx -= 1
                while is_valid(x, y) and grid[x][y] == seq[idx % 3]:
                    length += 1
                    x, y = x + dir2[0], y + dir2[1]
                    idx += 1
            return length
        
        max_length = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    for dir1, dir2 in directions:
                        max_length = max(max_length, get_length(i, j, dir1, dir2))
        
        return max_length