class Solution:
    def longestVShape(self, grid):
        def dfs(i, j, direction):
            if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]) or visited[i][j]:
                return 0
            if grid[i][j] != 1:
                return 0
            
            visited[i][j] = True
            length = 1 + dfs(i + direction[0], j + direction[1], direction)
            length = max(length, 1 + dfs(i + direction[1], j + direction[0], (direction[1], direction[0])))
            visited[i][j] = False
            
            return length
        
        max_length = 0
        visited = [[False for _ in range(len(grid[0]))] for _ in range(len(grid))]
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    max_length = max(max_length, dfs(i, j, (1, 1)))
                    max_length = max(max_length, dfs(i, j, (1, -1)))
                    max_length = max(max_length, dfs(i, j, (-1, 1)))
                    max_length = max(max_length, dfs(i, j, (-1, -1)))
        
        return max_length