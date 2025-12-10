class Solution:
    def maxScore(self, n, edges):
        adj_list = [[] for _ in range(n)]
        for a, b in edges:
            adj_list[a].append(b)
            adj_list[b].append(a)
        
        visited = [False] * n
        total_sum = 0
        
        def dfs(node):
            nonlocal total_sum
            visited[node] = True
            for neighbor in adj_list[node]:
                if not visited[neighbor]:
                    total_sum += (node + 1) * (neighbor + 1)
                    dfs(neighbor)
        
        dfs(0)
        return total_sum