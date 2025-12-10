class Solution:
    def solve(self, edges, queries):
        MOD = 10**9 + 7

        from collections import defaultdict, deque

        n = len(edges) + 1
        graph = defaultdict(list)
        
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        parent = [-1] * (n + 1)
        depth = [-1] * (n + 1)
        depth[1] = 0

        def bfs():
            queue = deque([1])
            while queue:
                node = queue.popleft()
                for neighbor in graph[node]:
                    if depth[neighbor] == -1:
                        parent[neighbor] = node
                        depth[neighbor] = depth[node] + 1
                        queue.append(neighbor)

        bfs()

        def lca(u, v):
            if depth[u] < depth[v]:
                u, v = v, u
            while depth[u] > depth[v]:
                u = parent[u]
            while u != v:
                u = parent[u]
                v = parent[v]
            return u

        def path_length(u, v):
            lca_node = lca(u, v)
            return depth[u] + depth[v] - 2 * depth[lca_node]

        results = []
        for u, v in queries:
            length = path_length(u, v)
            if length % 2 == 1:
                results.append(pow(2, length, MOD))
            else:
                results.append(0)

        return results
