class Solution:
    def minCost(self, n, edges):
        graph = {i: [] for i in range(n)}
        for u, v, w in edges:
            graph[u].append((v, w))
        
        dp = [[float('inf')] * 2 for _ in range(n)]
        dp[0][0] = 0
        
        for u in range(n):
            for v, w in graph[u]:
                dp[v][0] = min(dp[v][0], dp[u][0] + w)
                dp[v][1] = min(dp[v][1], dp[u][1] + w)
                dp[v][1] = min(dp[v][1], dp[u][0] + 2 * w)
        
        return dp[n-1][0] if dp[n-1][0] < dp[n-1][1] else -1