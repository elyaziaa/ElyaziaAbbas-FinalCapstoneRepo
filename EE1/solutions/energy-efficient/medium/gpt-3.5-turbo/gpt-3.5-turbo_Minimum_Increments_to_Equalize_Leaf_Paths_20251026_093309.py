class Solution:
    def minCost(self, n, edges, cost):
        adj_list = [[] for _ in range(n)]
        for u, v in edges:
            adj_list[u].append(v)
            adj_list[v].append(u)
        
        def dfs(node, parent):
            if not adj_list[node]:
                return cost[node], 1
            
            total_cost, total_nodes = 0, 0
            for neighbor in adj_list[node]:
                if neighbor != parent:
                    neighbor_cost, neighbor_nodes = dfs(neighbor, node)
                    total_cost += neighbor_cost
                    total_nodes += neighbor_nodes
            
            total_cost += cost[node]
            total_nodes += 1
            
            return total_cost, total_nodes
        
        root_cost, root_nodes = dfs(0, -1)
        
        def dfs2(node, parent, target_cost):
            if not adj_list[node]:
                return abs(target_cost - cost[node])
            
            total_increments = 0
            for neighbor in adj_list[node]:
                if neighbor != parent:
                    total_increments += dfs2(neighbor, node, target_cost - cost[node])
            
            return total_increments
        
        return dfs2(0, -1, root_cost) - 1