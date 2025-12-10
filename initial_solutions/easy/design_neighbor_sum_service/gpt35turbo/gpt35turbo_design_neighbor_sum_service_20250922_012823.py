class NeighborSum:

    def __init__(self, grid):
        self.grid = grid

    def adjacentSum(self, value):
        n = len(self.grid)
        row, col = divmod(value, n)
        neighbors = [(row-1, col), (row+1, col), (row, col-1), (row, col+1)]
        total = 0
        for r, c in neighbors:
            if 0 <= r < n and 0 <= c < n:
                total += self.grid[r][c]
        return total

    def diagonalSum(self, value):
        n = len(self.grid)
        row, col = divmod(value, n)
        neighbors = [(row-1, col-1), (row-1, col+1), (row+1, col-1), (row+1, col+1)]
        total = 0
        for r, c in neighbors:
            if 0 <= r < n and 0 <= c < n:
                total += self.grid[r][c]
        return total