class Solution:
    def maxProfit(self, n, edges, score):
        from collections import defaultdict, deque
        
        # Create adjacency list and in-degree count
        adj = defaultdict(list)
        in_degree = [0] * n
        
        for u, v in edges:
            adj[u].append(v)
            in_degree[v] += 1
        
        # Topological sort using Kahn's algorithm
        zero_in_degree = deque()
        for i in range(n):
            if in_degree[i] == 0:
                zero_in_degree.append(i)
        
        topo_order = []
        while zero_in_degree:
            node = zero_in_degree.popleft()
            topo_order.append(node)
            for neighbor in adj[node]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    zero_in_degree.append(neighbor)
        
        # Sort nodes by score in descending order
        sorted_nodes = sorted(topo_order, key=lambda x: score[x], reverse=True)
        
        # Calculate maximum profit
        max_profit = 0
        for i, node in enumerate(sorted_nodes):
            max_profit += score[node] * (i + 1)
        
        return max_profit