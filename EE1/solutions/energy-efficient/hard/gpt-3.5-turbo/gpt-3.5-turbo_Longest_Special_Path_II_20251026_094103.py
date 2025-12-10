class Solution:
    def solve(self, edges, nums):
        graph = {}
        for u, v, length in edges:
            if u not in graph:
                graph[u] = []
            if v not in graph:
                graph[v] = []
            graph[u].append((v, length))
            graph[v].append((u, length))
        
        def dfs(node, parent, path):
            nonlocal max_length, max_nodes
            path.append(nums[node])
            if len(path) > max_length:
                max_length = len(path)
                max_nodes = len(set(path))
            for neighbor, length in graph[node]:
                if neighbor != parent:
                    dfs(neighbor, node, path)
            path.pop()
        
        max_length = 0
        max_nodes = 0
        dfs(0, -1, [])
        
        return [max_length, max_nodes]