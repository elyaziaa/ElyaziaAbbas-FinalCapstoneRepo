class Solution:
    def assignEdgeWeights(self, edges):
        MOD = 10**9 + 7
        
        def dfs(node, parent, depth):
            if depth == max_depth:
                return 1
            total = 0
            for child in graph[node]:
                if child != parent:
                    total += dfs(child, node, depth + 1)
            return total % 2
        
        graph = [[] for _ in range(len(edges) + 2)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        max_depth = 0
        stack = [(1, 0, 1)]
        while stack:
            node, parent, depth = stack.pop()
            max_depth = max(max_depth, depth)
            for child in graph[node]:
                if child != parent:
                    stack.append((child, node, depth + 1))
        
        return dfs(1, 0, 1) % MOD