class Solution:
    def maxPathScore(self, edges, online, k):
        n = len(online)
        graph = {i: [] for i in range(n)}
        for u, v, cost in edges:
            graph[u].append((v, cost))

        dp = [[float('inf')] * (k + 1) for _ in range(n)]
        dp[0][0] = 0

        def dfs(node):
            if online[node]:
                for nei, cost in graph[node]:
                    dfs(nei)
                    for i in range(k - cost + 1):
                        dp[node][i + cost] = min(dp[node][i + cost], dp[nei][i])

        dfs(0)

        for i in range(k, -1, -1):
            if dp[n - 1][i] != float('inf'):
                return i

        return -1