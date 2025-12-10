class Solution:
    def solve(self, n):
        if n == 0:
            return [[0]]
        
        prev = self.solve(n-1)
        size = 2**n
        grid = [[0 for _ in range(size)] for _ in range(size)]
        
        for i in range(size):
            for j in range(size):
                if i < size//2 and j < size//2:
                    grid[i][j] = prev[i][j] + 3*(size//2)**2
                elif i < size//2 and j >= size//2:
                    grid[i][j] = prev[i][j-size//2] + 2*(size//2)**2
                elif i >= size//2 and j >= size//2:
                    grid[i][j] = prev[i-size//2][j-size//2] + (size//2)**2
                else:
                    grid[i][j] = prev[i-size//2][j] + 3*(size//2)**2
        
        return grid