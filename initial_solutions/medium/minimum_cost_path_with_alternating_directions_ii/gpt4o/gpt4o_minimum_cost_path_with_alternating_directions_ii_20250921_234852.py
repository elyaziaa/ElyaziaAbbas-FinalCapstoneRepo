class Solution:
    def minCost(self, m, n, waitCost):
        import heapq
        
        def entry_cost(i, j):
            return (i + 1) * (j + 1)
        
        directions = [(0, 1), (1, 0)]
        pq = [(entry_cost(0, 0), 0, 0, 1)]  # (cost, x, y, time)
        visited = {}
        
        while pq:
            cost, x, y, time = heapq.heappop(pq)
            
            if (x, y) == (m - 1, n - 1):
                return cost
            
            if (x, y, time % 2) in visited and visited[(x, y, time % 2)] <= cost:
                continue
            
            visited[(x, y, time % 2)] = cost
            
            if time % 2 == 1:  # odd time, move
                for dx, dy in directions:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < m and 0 <= ny < n:
                        heapq.heappush(pq, (cost + entry_cost(nx, ny), nx, ny, time + 1))
            else:  # even time, wait
                heapq.heappush(pq, (cost + waitCost[x][y], x, y, time + 1))