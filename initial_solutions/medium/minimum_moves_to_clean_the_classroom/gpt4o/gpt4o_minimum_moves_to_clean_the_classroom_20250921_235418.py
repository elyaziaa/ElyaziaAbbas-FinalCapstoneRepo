class Solution:
    def minMoves(self, classroom, energy):
        from collections import deque
        
        m, n = len(classroom), len(classroom[0])
        litter_positions = []
        start = None
        
        for i in range(m):
            for j in range(n):
                if classroom[i][j] == 'S':
                    start = (i, j)
                elif classroom[i][j] == 'L':
                    litter_positions.append((i, j))
        
        if not litter_positions:
            return 0
        
        def bfs(start, energy):
            queue = deque([(start[0], start[1], energy, 0)])
            visited = set()
            visited.add((start[0], start[1], energy))
            litter_collected = set()
            
            while queue:
                x, y, e, moves = queue.popleft()
                
                if (x, y) in litter_positions:
                    litter_collected.add((x, y))
                    if len(litter_collected) == len(litter_positions):
                        return moves
                
                for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < m and 0 <= ny < n and classroom[nx][ny] != 'X':
                        if classroom[nx][ny] == 'R':
                            new_energy = energy
                        else:
                            new_energy = e - 1
                        
                        if new_energy >= 0 and (nx, ny, new_energy) not in visited:
                            visited.add((nx, ny, new_energy))
                            queue.append((nx, ny, new_energy, moves + 1))
            
            return -1
        
        return bfs(start, energy)