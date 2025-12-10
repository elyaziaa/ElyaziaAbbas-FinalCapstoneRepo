class Solution:
    def solve(self, edges):
        MOD = 10**9 + 7
        
        adj_list = {}
        for u, v in edges:
            if u not in adj_list:
                adj_list[u] = []
            if v not in adj_list:
                adj_list[v] = []
            adj_list[u].append(v)
            adj_list[v].append(u)
        
        def dfs(node, parent, depth):
            max_depth = depth
            for neighbor in adj_list[node]:
                if neighbor != parent:
                    max_depth = max(max_depth, dfs(neighbor, node, depth + 1))
            return max_depth
        
        max_depth = dfs(1, -1, 0)
        
        def count_odd_paths(node, parent, depth):
            if depth == max_depth:
                return 1
            count = 0
            for neighbor in adj_list[node]:
                if neighbor != parent:
                    count += count_odd_paths(neighbor, node, depth + 1)
            return count
        
        return count_odd_paths(1, -1, 0) % MOD