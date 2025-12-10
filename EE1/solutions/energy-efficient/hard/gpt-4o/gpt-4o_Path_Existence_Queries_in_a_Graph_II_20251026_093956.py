```python
from collections import deque

class Solution:
    def solve(self, n, nums, maxDiff, queries):
        def bfs(start, end):
            if start == end:
                return 0
            queue = deque([(start, 0)])
            visited = set([start])
            while queue:
                node, dist = queue.popleft()
                for neighbor in graph[node]:
                    if neighbor not in visited:
                        if neighbor == end:
                            return dist + 1
                        visited.add(neighbor)
                        queue.append((neighbor, dist + 1))
            return -1

        graph = [[] for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                if abs(nums[i] - nums[j]) <= maxDiff:
                    graph[i].append(j)
                    graph[j].append(i)

        result = []
        for u, v in queries:
            result.append(bfs(u, v))
        return result
```