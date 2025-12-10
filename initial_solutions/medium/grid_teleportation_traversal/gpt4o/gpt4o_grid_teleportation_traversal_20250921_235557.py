class Solution:
    def minMoves(self, matrix):
        from collections import deque, defaultdict
        
        m, n = len(matrix), len(matrix[0])
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        portals = defaultdict(list)
        
        for i in range(m):
            for j in range(n):
                if 'A' <= matrix[i][j] <= 'Z':
                    portals[matrix[i][j]].append((i, j))
        
        queue = deque([(0, 0, 0)])
        visited = set((0, 0))
        used_portals = set()
        
        while queue:
            x, y, moves = queue.popleft()
            
            if (x, y) == (m - 1, n - 1):
                return moves
            
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 0 <= nx < m and 0 <= ny < n and (nx, ny) not in visited and matrix[nx][ny] != '#':
                    visited.add((nx, ny))
                    queue.append((nx, ny, moves + 1))
            
            if 'A' <= matrix[x][y] <= 'Z' and matrix[x][y] not in used_portals:
                used_portals.add(matrix[x][y])
                for px, py in portals[matrix[x][y]]:
                    if (px, py) != (x, y) and (px, py) not in visited:
                        visited.add((px, py))
                        queue.append((px, py, moves))
        
        return -1