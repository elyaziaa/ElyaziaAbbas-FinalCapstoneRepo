class Solution:
    def maxProfit(self, n, present, future, hierarchy, budget):
        def dfs(node):
            nonlocal total_profit
            profit = future[node] - present[node]
            if profit > 0:
                total_profit += profit
            for child in graph.get(node, []):
                dfs(child)
        
        graph = {}
        for u, v in hierarchy:
            if u not in graph:
                graph[u] = []
            graph[u].append(v)
        
        total_profit = 0
        dfs(1)
        
        return min(total_profit, budget)