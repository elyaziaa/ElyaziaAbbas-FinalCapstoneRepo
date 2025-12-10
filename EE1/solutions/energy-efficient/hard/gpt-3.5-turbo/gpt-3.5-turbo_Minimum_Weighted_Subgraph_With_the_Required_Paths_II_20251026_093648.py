class Solution:
    def solve(self, edges, queries):
        graph = {}
        for u, v, w in edges:
            if u not in graph:
                graph[u] = {}
            if v not in graph:
                graph[v] = {}
            graph[u][v] = w
            graph[v][u] = w
        
        def dfs(node, parent, target, path, total):
            if node == target:
                path.append(total)
                return
            for neighbor, weight in graph[node].items():
                if neighbor != parent:
                    dfs(neighbor, node, target, path, total + weight)
        
        result = []
        for src1, src2, dest in queries:
            path1 = []
            path2 = []
            dfs(src1, -1, dest, path1, 0)
            dfs(src2, -1, dest, path2, 0)
            min_weight = float('inf')
            for p1 in path1:
                for p2 in path2:
                    min_weight = min(min_weight, p1 + p2)
            result.append(min_weight)
        
        return result