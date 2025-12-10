class Solution:
    def assignEdgeWeights(self, edges, queries):
        MOD = 10**9 + 7
        
        def dfs(node, parent, odd, even):
            for child in graph[node]:
                if child == parent:
                    continue
                dfs(child, node, odd, even)
            
            if node != 1:
                if (odd[node] + even[node]) % 2 == 0:
                    even[parent] = (even[parent] + odd[node]) % MOD
                    odd[parent] = (odd[parent] + even[node]) % MOD
                else:
                    even[parent] = (even[parent] + even[node]) % MOD
                    odd[parent] = (odd[parent] + odd[node]) % MOD
        
        graph = {i: [] for i in range(1, len(edges) + 2)}
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        odd = [0] * (len(edges) + 2)
        even = [0] * (len(edges) + 2)
        
        dfs(1, 0, odd, even)
        
        result = []
        for u, v in queries:
            result.append(odd[u] * odd[v] % MOD)
        
        return result