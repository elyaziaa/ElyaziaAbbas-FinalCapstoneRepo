class Solution:
    def minCost(self, m, n, waitCost):
        for i in range(m):
            for j in range(n):
                waitCost[i][j] *= -1
        
        for i in range(1, m):
            waitCost[i][0] += waitCost[i-1][0]
        
        for j in range(1, n):
            waitCost[0][j] += waitCost[0][j-1]
        
        for i in range(1, m):
            for j in range(1, n):
                waitCost[i][j] += max(waitCost[i-1][j], waitCost[i][j-1])
        
        return waitCost[-1][-1] * -1 + (m + n - 2)