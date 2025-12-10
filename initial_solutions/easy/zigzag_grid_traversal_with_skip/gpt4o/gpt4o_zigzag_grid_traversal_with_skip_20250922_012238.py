class Solution:
    def zigzagTraversal(self, grid):
        result = []
        m, n = len(grid), len(grid[0])
        skip = False
        
        for i in range(m):
            if i % 2 == 0:
                for j in range(n):
                    if not skip:
                        result.append(grid[i][j])
                    skip = not skip
            else:
                for j in range(n-1, -1, -1):
                    if not skip:
                        result.append(grid[i][j])
                    skip = not skip
        
        return result