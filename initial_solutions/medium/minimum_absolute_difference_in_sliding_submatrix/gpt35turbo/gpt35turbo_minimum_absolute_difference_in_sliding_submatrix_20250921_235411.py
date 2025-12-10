class Solution:
    def minAbsDiff(self, grid, k: int):
        m, n = len(grid), len(grid[0])
        ans = []
        for i in range(m - k + 1):
            row = []
            for j in range(n - k + 1):
                submatrix = []
                for x in range(i, i + k):
                    for y in range(j, j + k):
                        submatrix.append(grid[x][y])
                submatrix.sort()
                min_diff = float('inf')
                for idx in range(1, len(submatrix)):
                    min_diff = min(min_diff, abs(submatrix[idx] - submatrix[idx - 1]))
                row.append(min_diff)
            ans.append(row)
        return ans