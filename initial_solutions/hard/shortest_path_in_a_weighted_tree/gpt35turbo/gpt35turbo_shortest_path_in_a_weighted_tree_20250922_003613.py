class Solution:
    def treeQueries(self, n, edges, queries):
        graph = {i: [] for i in range(1, n + 1)}
        for edge in edges:
            u, v, w = edge
            graph[u].append((v, w))
            graph[v].append((u, w))
        
        dist = {i: float('inf') for i in range(1, n + 1)}
        dist[1] = 0
        
        def dfs(node, parent, weight):
            dist[node] = weight
            for neighbor, w in graph[node]:
                if neighbor != parent:
                    dfs(neighbor, node, weight + w)
        
        dfs(1, -1, 0)
        
        result = []
        for query in queries:
            if query[0] == 2:
                result.append(dist[query[1]])
            else:
                u, v, w = query[1:]
                if dist[u] < dist[v]:
                    u, v = v, u
                dfs(u, v, w)
        
        return result