class Solution:

    class NeighborSum:

        def __init__(self, grid):
            self.grid = grid
            self.n = len(grid)
            self.position_map = {}
            for i in range(self.n):
                for j in range(self.n):
                    self.position_map[grid[i][j]] = (i, j)

        def adjacentSum(self, value):
            if value not in self.position_map:
                return 0
            i, j = self.position_map[value]
            adjacent_positions = [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]
            total_sum = 0
            for x, y in adjacent_positions:
                if 0 <= x < self.n and 0 <= y < self.n:
                    total_sum += self.grid[x][y]
            return total_sum

        def diagonalSum(self, value):
            if value not in self.position_map:
                return 0
            i, j = self.position_map[value]
            diagonal_positions = [(i-1, j-1), (i-1, j+1), (i+1, j-1), (i+1, j+1)]
            total_sum = 0
            for x, y in diagonal_positions:
                if 0 <= x < self.n and 0 <= y < self.n:
                    total_sum += self.grid[x][y]
            return total_sum