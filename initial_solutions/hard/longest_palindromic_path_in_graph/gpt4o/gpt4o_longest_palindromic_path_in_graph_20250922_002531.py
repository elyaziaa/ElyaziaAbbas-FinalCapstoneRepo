class Solution:
    def maxLen(self, n, edges, label):
        from collections import defaultdict
        
        def is_palindrome(s):
            return s == s[::-1]
        
        def dfs(node, path, visited):
            nonlocal max_length
            path.append(label[node])
            visited.add(node)
            if is_palindrome(path):
                max_length = max(max_length, len(path))
            for neighbor in graph[node]:
                if neighbor not in visited:
                    dfs(neighbor, path, visited)
            path.pop()
            visited.remove(node)
        
        graph = defaultdict(list)
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        max_length = 0
        for start_node in range(n):
            dfs(start_node, [], set())
        
        return max_length