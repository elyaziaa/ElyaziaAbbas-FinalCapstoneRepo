class Solution:
    def solve(self, edges, queries):
        MOD = 10**9 + 7
        
        def dfs(node, parent, graph, dp):
            dp[node][0] = 1
            dp[node][1] = 1
            
            for neighbor in graph[node]:
                if neighbor == parent:
                    continue
                dfs(neighbor, node, graph, dp)
                dp[node][0] = (dp[node][0] * (dp[neighbor][0] + dp[neighbor][1])) % MOD
                dp[node][1] = (dp[node][1] * dp[neighbor][0]) % MOD
        
        def count_odd_paths(u, v, graph, dp):
            res = 0
            for i in range(2):
                for j in range(2):
                    res = (res + dp[u][i] * dp[v][j]) % MOD
            return res
        
        n = len(edges) + 1
        graph = {i: [] for i in range(1, n + 1)}
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        dp = [[0, 0] for _ in range(n + 1)]
        dfs(1, -1, graph, dp)
        
        result = []
        for u, v in queries:
            result.append(count_odd_paths(u, v, graph, dp))
        
        return result