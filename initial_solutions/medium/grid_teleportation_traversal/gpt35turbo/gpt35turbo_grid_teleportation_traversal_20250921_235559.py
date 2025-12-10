class Solution:
    def minMoves(self, matrix):
        m, n = len(matrix), len(matrix[0])
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        portals = {}
        
        def dfs(x, y, moves):
            if x == m - 1 and y == n - 1:
                return moves
            
            if (x, y) in portals:
                x, y = portals[(x, y)]
                return dfs(x, y, moves)
            
            min_moves = float('inf')
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 0 <= nx < m and 0 <= ny < n and matrix[nx][ny] != '#':
                    new_moves = moves + 1
                    if matrix[nx][ny].isalpha() and matrix[nx][ny] not in portals:
                        portals[matrix[nx][ny]] = (nx, ny)
                    min_moves = min(min_moves, dfs(nx, ny, new_moves))
            
            return min_moves
        
        result = dfs(0, 0, 0)
        return result if result != float('inf') else -1