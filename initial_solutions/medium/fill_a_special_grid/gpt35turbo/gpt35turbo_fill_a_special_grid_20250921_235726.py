class Solution:
    def specialGrid(self, n):
        if n == 0:
            return [[0]]
        
        upper_left = self.specialGrid(n-1)
        upper_right = [[upper_left[i][j] + 2**(2*n-1) for j in range(2**(n-1))] for i in range(2**(n-1))]
        lower_left = [[upper_left[i][j] + 2**(2*n-1) for j in range(2**(n-1))] for i in range(2**(n-1))]
        lower_right = [[upper_left[i][j] + 2**(2*n) for j in range(2**(n-1))] for i in range(2**(n-1))]
        
        return upper_left + upper_right, lower_left + lower_right