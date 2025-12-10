class Solution:
    def reverseSubmatrix(self, grid, x, y, k):
        submatrix = grid[x:x+k]
        for i in range(k):
            submatrix[i] = submatrix[i][::-1]
        
        for i in range(k):
            grid[x+i][y:y+k] = submatrix[i]
        
        return grid