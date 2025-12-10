class Solution:
    def solve(self, n):
        def fill_grid(n):
            if n == 0:
                return [[0]]
            size = 2 ** n
            half_size = size // 2
            prev_grid = fill_grid(n - 1)
            new_grid = [[0] * size for _ in range(size)]
            offset = half_size * half_size
            for i in range(half_size):
                for j in range(half_size):
                    new_grid[i][j] = prev_grid[i][j] + 3 * offset
                    new_grid[i][j + half_size] = prev_grid[i][j]
                    new_grid[i + half_size][j] = prev_grid[i][j] + 2 * offset
                    new_grid[i + half_size][j + half_size] = prev_grid[i][j] + offset
            return new_grid

        return fill_grid(n)
