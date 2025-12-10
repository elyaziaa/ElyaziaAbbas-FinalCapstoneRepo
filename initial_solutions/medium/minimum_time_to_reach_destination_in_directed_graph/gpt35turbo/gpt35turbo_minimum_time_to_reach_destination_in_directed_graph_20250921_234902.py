class Solution:
    def minTime(self, n, edges):
        graph = {}
        for edge in edges:
            u, v, start, end = edge
            if u not in graph:
                graph[u] = []
            graph[u].append((v, start, end))
        
        dp = [float('inf')] * n
        dp[0] = 0
        
        for i in range(n):
            for j in range(n):
                if j in graph and i != j:
                    for v, start, end in graph[j]:
                        if dp[j] >= start:
                            dp[v] = min(dp[v], dp[j] + end - start)
        
        return dp[n - 1] if dp[n - 1] != float('inf') else -1