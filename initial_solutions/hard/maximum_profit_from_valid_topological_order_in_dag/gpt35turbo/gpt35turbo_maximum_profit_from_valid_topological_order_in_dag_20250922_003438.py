class Solution:
    def maxProfit(self, n, edges, score):
        def dfs(node):
            if node in memo:
                return memo[node]
            
            max_profit = score[node]
            for neighbor in graph[node]:
                max_profit = max(max_profit, score[node] + dfs(neighbor))
            
            memo[node] = max_profit
            return max_profit
        
        graph = {i: [] for i in range(n)}
        for u, v in edges:
            graph[u].append(v)
        
        memo = {}
        max_profit = 0
        for node in range(n):
            max_profit = max(max_profit, dfs(node))
        
        return max_profit * n