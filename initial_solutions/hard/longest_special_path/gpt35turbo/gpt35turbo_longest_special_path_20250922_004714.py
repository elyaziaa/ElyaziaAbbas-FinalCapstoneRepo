class Solution:
    def longestSpecialPath(self, edges, nums):
        graph = defaultdict(list)
        for u, v, length in edges:
            graph[u].append((v, length))
            graph[v].append((u, length))
        
        def dfs(node, parent):
            nonlocal longest_path
            nonlocal min_nodes
            
            path_lengths = []
            for neighbor, length in graph[node]:
                if neighbor != parent:
                    path_lengths.append(dfs(neighbor, node) + length)
            
            path_lengths.sort(reverse=True)
            
            if len(path_lengths) >= 2:
                longest_path = max(longest_path, path_lengths[0] + path_lengths[1])
            
            if path_lengths:
                min_nodes = min(min_nodes, len(path_lengths) + 1)
            
            return path_lengths[0] if path_lengths else 0
        
        longest_path = 0
        min_nodes = float('inf')
        dfs(0, -1)
        
        return [longest_path, min_nodes]