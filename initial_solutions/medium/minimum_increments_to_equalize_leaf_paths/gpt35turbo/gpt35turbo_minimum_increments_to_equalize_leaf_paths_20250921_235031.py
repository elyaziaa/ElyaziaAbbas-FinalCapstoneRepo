class Solution:
    def minIncrease(self, n, edges, cost):
        adj_list = [[] for _ in range(n)]
        for u, v in edges:
            adj_list[u].append(v)
            adj_list[v].append(u)
        
        def dfs(node, parent):
            if not adj_list[node]:
                return cost[node], 0
            
            total_increase = 0
            total_sum = cost[node]
            max_child_sum = 0
            
            for child in adj_list[node]:
                if child == parent:
                    continue
                child_sum, child_increase = dfs(child, node)
                total_sum += child_sum
                max_child_sum = max(max_child_sum, child_sum)
                total_increase += child_increase
            
            total_increase = max(total_increase, total_sum - max_child_sum)
            
            return total_sum, total_increase
        
        return dfs(0, -1)[1]