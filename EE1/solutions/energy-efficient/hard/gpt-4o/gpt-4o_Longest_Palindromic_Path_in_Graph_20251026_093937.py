class Solution:
    def solve(self, n, edges, label):
        from collections import defaultdict
        
        def is_palindrome(s):
            return s == s[::-1]
        
        graph = defaultdict(list)
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        def dfs(node, visited, path):
            visited.add(node)
            path.append(label[node])
            max_len = 0
            if is_palindrome(path):
                max_len = len(path)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    max_len = max(max_len, dfs(neighbor, visited, path))
            path.pop()
            visited.remove(node)
            return max_len
        
        max_palindrome_length = 0
        for start_node in range(n):
            max_palindrome_length = max(max_palindrome_length, dfs(start_node, set(), []))
        
        return max_palindrome_length
