class Solution:
    def solve(self, n, edges, k, t):
        from collections import defaultdict, deque
        
        # Create adjacency list
        graph = defaultdict(list)
        for u, v, w in edges:
            graph[u].append((v, w))
        
        # Topological sort using Kahn's algorithm
        in_degree = [0] * n
        for u, v, w in edges:
            in_degree[v] += 1
        
        queue = deque()
        for i in range(n):
            if in_degree[i] == 0:
                queue.append(i)
        
        topo_order = []
        while queue:
            node = queue.popleft()
            topo_order.append(node)
            for neighbor, weight in graph[node]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)
        
        # DP table to store max weight sum for paths with exactly j edges ending at node i
        dp = [[-float('inf')] * (k + 1) for _ in range(n)]
        
        # Initialize paths with 0 edges
        for i in range(n):
            dp[i][0] = 0
        
        # Fill DP table
        for node in topo_order:
            for edges_used in range(k):
                if dp[node][edges_used] != -float('inf'):
                    for neighbor, weight in graph[node]:
                        if edges_used + 1 <= k:
                            dp[neighbor][edges_used + 1] = max(dp[neighbor][edges_used + 1], dp[node][edges_used] + weight)
        
        # Find the maximum weight sum for paths with exactly k edges and less than t
        max_weight_sum = -1
        for i in range(n):
            if dp[i][k] < t:
                max_weight_sum = max(max_weight_sum, dp[i][k])
        
        return max_weight_sum if max_weight_sum != -1 else -1
