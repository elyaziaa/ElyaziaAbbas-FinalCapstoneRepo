class Solution:
    def maxProfit(self, n, present, future, hierarchy, budget):
        def dfs(node):
            nonlocal profit
            if node not in graph:
                return present[node-1], future[node-1]
            buy_price, sell_price = present[node-1], future[node-1]
            for child in graph[node]:
                buy_child, sell_child = dfs(child)
                buy_price = min(buy_price, buy_child)
                sell_price = max(sell_price, sell_child)
            if buy_price * 2 <= present[node-1]:
                profit += sell_price - buy_price
                return buy_price, sell_price
            return present[node-1], future[node-1]
        
        graph = {}
        for u, v in hierarchy:
            if u not in graph:
                graph[u] = []
            graph[u].append(v)
        
        profit = 0
        dfs(1)
        return profit