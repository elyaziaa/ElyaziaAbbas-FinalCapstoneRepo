class Solution:
    def minCost(self, grid, k):
        import heapq
        m, n = len(grid), len(grid[0])
        directions = [(0, 1), (1, 0)]
        pq = [(grid[0][0], 0, 0, k)]
        costs = {(0, 0, k): grid[0][0]}
        
        while pq:
            cost, x, y, teleports = heapq.heappop(pq)
            if (x, y) == (m - 1, n - 1):
                return cost
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 0 <= nx < m and 0 <= ny < n:
                    new_cost = cost + grid[nx][ny]
                    if (nx, ny, teleports) not in costs or new_cost < costs[(nx, ny, teleports)]:
                        costs[(nx, ny, teleports)] = new_cost
                        heapq.heappush(pq, (new_cost, nx, ny, teleports))
            if teleports > 0:
                for nx in range(m):
                    for ny in range(n):
                        if grid[nx][ny] <= grid[x][y]:
                            if (nx, ny, teleports - 1) not in costs or cost < costs[(nx, ny, teleports - 1)]:
                                costs[(nx, ny, teleports - 1)] = cost
                                heapq.heappush(pq, (cost, nx, ny, teleports - 1))