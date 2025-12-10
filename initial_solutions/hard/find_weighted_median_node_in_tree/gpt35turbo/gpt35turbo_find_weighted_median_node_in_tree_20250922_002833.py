class Solution:
    def findMedian(self, n, edges, queries):
        def dfs(node, parent, path_sum, half_sum):
            if path_sum >= half_sum:
                return node
            for child, weight in graph[node]:
                if child != parent:
                    res = dfs(child, node, path_sum + weight, half_sum)
                    if res != -1:
                        return res
            return -1
        
        graph = [[] for _ in range(n)]
        for u, v, w in edges:
            graph[u].append((v, w))
            graph[v].append((u, w))
        
        ans = []
        for u, v in queries:
            total_weight = sum(w for _, w in graph[u])
            half_sum = total_weight / 2
            ans.append(dfs(u, -1, 0, half_sum))
        
        return ans