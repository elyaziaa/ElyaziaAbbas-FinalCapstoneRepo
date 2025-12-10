class Solution:
    def kthSmallestPathXORSum(self, par, vals, queries):
        def dfs(node, xor, path_xor):
            path_xor ^= vals[node]
            xor.append(path_xor)
            for child in graph[node]:
                dfs(child, xor, path_xor)
        
        n = len(par)
        graph = {i: [] for i in range(n)}
        for i, p in enumerate(par):
            if p != -1:
                graph[p].append(i)
        
        result = []
        for u, k in queries:
            xor = []
            dfs(u, xor, 0)
            xor.sort()
            result.append(xor[k-1] if k <= len(set(xor)) else -1)
        
        return result