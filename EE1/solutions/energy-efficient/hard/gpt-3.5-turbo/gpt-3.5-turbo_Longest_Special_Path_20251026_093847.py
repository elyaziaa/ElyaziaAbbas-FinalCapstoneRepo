class Solution:
    def solve(self, edges, nums):
        tree = {}
        for u, v, length in edges:
            if u not in tree:
                tree[u] = []
            if v not in tree:
                tree[v] = []
            tree[u].append((v, length))
            tree[v].append((u, length))
        
        def dfs(node, parent, path):
            nonlocal longest, min_nodes
            path.append(nums[node])
            longest_path = 0
            for neighbor, length in tree[node]:
                if neighbor != parent:
                    if nums[neighbor] not in path:
                        longest_path = max(longest_path, length + dfs(neighbor, node, path[:]))
            longest = max(longest, longest_path)
            min_nodes = min(min_nodes, len(path))
            return longest_path
        
        longest = 0
        min_nodes = float('inf')
        dfs(0, -1, [])
        
        return [longest, min_nodes]