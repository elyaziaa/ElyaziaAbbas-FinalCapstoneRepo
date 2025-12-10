class Solution:
    def findMedian(self, n, edges, queries):
        from collections import defaultdict, deque

        def bfs_find_path(start, end):
            queue = deque([(start, [])])
            visited = set()
            while queue:
                node, path = queue.popleft()
                if node == end:
                    return path
                visited.add(node)
                for neighbor, weight in graph[node]:
                    if neighbor not in visited:
                        queue.append((neighbor, path + [(neighbor, weight)]))
            return []

        graph = defaultdict(list)
        for u, v, w in edges:
            graph[u].append((v, w))
            graph[v].append((u, w))

        ans = []
        for u, v in queries:
            path = bfs_find_path(u, v)
            total_weight = sum(weight for _, weight in path)
            half_weight = total_weight / 2
            current_weight = 0
            median_node = u
            for node, weight in path:
                current_weight += weight
                if current_weight >= half_weight:
                    median_node = node
                    break
            ans.append(median_node)
        
        return ans