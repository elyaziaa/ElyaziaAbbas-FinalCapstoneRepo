class Solution:
    def longestSpecialPath(self, edges, nums):
        from collections import defaultdict
        
        # Build the tree
        tree = defaultdict(list)
        for u, v, length in edges:
            tree[u].append((v, length))
            tree[v].append((u, length))
        
        # DFS to find the longest special path
        def dfs(node, parent, path_values):
            max_length = 0
            min_nodes = float('inf')
            for neighbor, length in tree[node]:
                if neighbor == parent:
                    continue
                if nums[neighbor] not in path_values:
                    path_values.add(nums[neighbor])
                    child_length, child_nodes = dfs(neighbor, node, path_values)
                    path_values.remove(nums[neighbor])
                    total_length = child_length + length
                    if total_length > max_length:
                        max_length = total_length
                        min_nodes = child_nodes + 1
                    elif total_length == max_length:
                        min_nodes = min(min_nodes, child_nodes + 1)
            return max_length, min_nodes
        
        # Start DFS from the root node 0
        result_length, result_nodes = dfs(0, -1, {nums[0]})
        return [result_length, result_nodes]