class Solution:
    def maxWeightedPath(self, n, edges, k, t):
        graph = {i: [] for i in range(n)}
        for u, v, w in edges:
            graph[u].append((v, w))

        dp = [[-1] * n for _ in range(k + 1)]
        for u in range(n):
            dp[0][u] = 0

        for i in range(1, k + 1):
            for u in range(n):
                for v, w in graph[u]:
                    if dp[i - 1][v] != -1:
                        dp[i][u] = max(dp[i][u], dp[i - 1][v] + w)

        result = -1
        for u in range(n):
            if dp[k][u] < t:
                result = max(result, dp[k][u])

        return result