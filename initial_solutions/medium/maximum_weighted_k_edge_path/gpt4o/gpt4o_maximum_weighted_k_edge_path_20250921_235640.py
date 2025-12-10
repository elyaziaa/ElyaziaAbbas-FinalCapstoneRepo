class Solution:
    def maxWeight(self, n, edges, k, t):
        from collections import defaultdict
        import heapq

        graph = defaultdict(list)
        for u, v, w in edges:
            graph[u].append((v, w))

        dp = [[-1] * (k + 1) for _ in range(n)]
        dp[0][0] = 0

        for _ in range(k):
            new_dp = [row[:] for row in dp]
            for u in range(n):
                for v, w in graph[u]:
                    for e in range(k):
                        if dp[u][e] != -1:
                            new_weight = dp[u][e] + w
                            if new_weight < t:
                                new_dp[v][e + 1] = max(new_dp[v][e + 1], new_weight)
            dp = new_dp

        max_weight = -1
        for i in range(n):
            max_weight = max(max_weight, dp[i][k])

        return max_weight