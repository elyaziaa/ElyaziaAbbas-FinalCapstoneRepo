class Solution:
    def longestPalindromePath(self, n, edges, label):
        def dfs(node, parent, path):
            nonlocal max_length
            path[label[node]] += 1
            max_length = max(max_length, sum(v % 2 == 1 for v in path))
            for nei in graph[node]:
                if nei != parent:
                    dfs(nei, node, path.copy())
        
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        max_length = 0
        dfs(0, -1, defaultdict(int))
        
        return max_length