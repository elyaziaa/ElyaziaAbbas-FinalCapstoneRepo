class Solution:
    def solve(self, n, edges, queries):
        def dfs(node, parent, path_sum, target):
            if path_sum >= target:
                return node
            for child, weight in graph[node]:
                if child != parent:
                    res = dfs(child, node, path_sum + weight, target)
                    if res is not None:
                        return res
            return None
        
        graph = [[] for _ in range(n)]
        for u, v, w in edges:
            graph[u].append((v, w))
            graph[v].append((u, w))
        
        ans = []
        for u, v in queries:
            total_weight = sum(w for _, w in graph[u])
            target = total_weight / 2
            ans.append(dfs(u, -1, 0, target))
        
        return ans