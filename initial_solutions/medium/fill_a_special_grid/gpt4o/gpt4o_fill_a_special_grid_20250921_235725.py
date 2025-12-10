class Solution:
    def specialGrid(self, n):
        def fill_grid(size, start):
            if size == 1:
                return [[start]]
            half = size // 2
            top_right = fill_grid(half, start)
            bottom_right = fill_grid(half, start + half * half)
            bottom_left = fill_grid(half, start + 2 * half * half)
            top_left = fill_grid(half, start + 3 * half * half)
            
            grid = [[0] * size for _ in range(size)]
            for i in range(half):
                for j in range(half):
                    grid[i][j + half] = top_right[i][j]
                    grid[i + half][j + half] = bottom_right[i][j]
                    grid[i + half][j] = bottom_left[i][j]
                    grid[i][j] = top_left[i][j]
            return grid
        
        return fill_grid(2**n, 0)