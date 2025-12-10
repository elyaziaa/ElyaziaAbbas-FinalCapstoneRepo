class Solution:
    def solve(self, edges, nums):
        from collections import defaultdict, deque
        
        def dfs(node, parent):
            max_length = 0
            min_nodes = float('inf')
            path_lengths = []
            
            for neighbor, length in graph[node]:
                if neighbor == parent:
                    continue
                if nums[neighbor] in visited:
                    continue
                visited.add(nums[neighbor])
                child_length, child_nodes = dfs(neighbor, node)
                visited.remove(nums[neighbor])
                path_lengths.append((child_length + length, child_nodes + 1))
            
            path_lengths.sort(reverse=True, key=lambda x: (x[0], -x[1]))
            
            if path_lengths:
                max_length = path_lengths[0][0]
                min_nodes = path_lengths[0][1]
            
            if len(path_lengths) > 1:
                combined_length = path_lengths[0][0] + path_lengths[1][0]
                combined_nodes = path_lengths[0][1] + path_lengths[1][1] - 1
                if combined_length > max_length or (combined_length == max_length and combined_nodes < min_nodes):
                    max_length = combined_length
                    min_nodes = combined_nodes
            
            return max_length, min_nodes
        
        graph = defaultdict(list)
        for u, v, length in edges:
            graph[u].append((v, length))
            graph[v].append((u, length))
        
        visited = set()
        visited.add(nums[0])
        result = dfs(0, -1)
        
        return result
