class Solution:
    def solve(self, edges, queries):
        from collections import defaultdict, deque

        def bfs(start):
            dist = [-1] * n
            dist[start] = 0
            queue = deque([start])
            while queue:
                node = queue.popleft()
                for neighbor, weight in graph[node]:
                    if dist[neighbor] == -1:
                        dist[neighbor] = dist[node] + weight
                        queue.append(neighbor)
            return dist

        n = len(edges) + 1
        graph = defaultdict(list)
        for u, v, w in edges:
            graph[u].append((v, w))
            graph[v].append((u, w))

        results = []
        for src1, src2, dest in queries:
            dist_from_src1 = bfs(src1)
            dist_from_src2 = bfs(src2)
            dist_from_dest = bfs(dest)

            min_weight = float('inf')
            for i in range(n):
                if dist_from_src1[i] != -1 and dist_from_src2[i] != -1 and dist_from_dest[i] != -1:
                    total_weight = dist_from_src1[i] + dist_from_src2[i] + dist_from_dest[i]
                    min_weight = min(min_weight, total_weight)

            results.append(min_weight)

        return results
