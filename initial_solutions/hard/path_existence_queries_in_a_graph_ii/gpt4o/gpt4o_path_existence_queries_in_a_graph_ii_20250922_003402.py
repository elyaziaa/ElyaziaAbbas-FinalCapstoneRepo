class Solution:
    def pathExistenceQueries(self, n, nums, maxDiff, queries):
        from collections import deque, defaultdict
        
        # Build the graph
        graph = defaultdict(list)
        for i in range(n):
            for j in range(i + 1, n):
                if abs(nums[i] - nums[j]) <= maxDiff:
                    graph[i].append(j)
                    graph[j].append(i)
        
        # Function to find shortest path using BFS
        def bfs(start, end):
            if start == end:
                return 0
            visited = set()
            queue = deque([(start, 0)])
            visited.add(start)
            while queue:
                node, dist = queue.popleft()
                for neighbor in graph[node]:
                    if neighbor == end:
                        return dist + 1
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor, dist + 1))
            return -1
        
        # Process each query
        answer = []
        for u, v in queries:
            answer.append(bfs(u, v))
        
        return answer