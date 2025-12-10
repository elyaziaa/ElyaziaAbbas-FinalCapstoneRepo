class Solution:
    def zigzagTraversal(self, grid):
        result = []
        for i in range(len(grid)):
            if i % 2 == 0:
                for j in range(len(grid[i])):
                    if j % 2 == 0:
                        result.append(grid[i][j])
            else:
                for j in range(len(grid[i])-1, -1, -1):
                    if j % 2 != 0:
                        result.append(grid[i][j])
        return result