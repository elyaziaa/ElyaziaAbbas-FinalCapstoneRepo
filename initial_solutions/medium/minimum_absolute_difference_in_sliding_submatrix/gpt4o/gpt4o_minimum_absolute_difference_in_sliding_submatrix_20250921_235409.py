class Solution:
    def minAbsDiff(self, grid, k):
        m, n = len(grid), len(grid[0])
        ans = [[0] * (n - k + 1) for _ in range(m - k + 1)]
        
        for i in range(m - k + 1):
            for j in range(n - k + 1):
                values = []
                for x in range(i, i + k):
                    for y in range(j, j + k):
                        values.append(grid[x][y])
                values.sort()
                min_diff = float('inf')
                for v in range(1, len(values)):
                    min_diff = min(min_diff, values[v] - values[v - 1])
                ans[i][j] = min_diff
        
        return ans