class Solution:
    def longestSpecialPath(self, edges, nums):
        graph = collections.defaultdict(list)
        for u, v, length in edges:
            graph[u].append((v, length))
            graph[v].append((u, length))
        
        def dfs(node, parent):
            nonlocal longest, min_nodes
            values = set([nums[node]])
            for child, length in graph[node]:
                if child != parent:
                    child_values = dfs(child, node)
                    if len(child_values) > len(values):
                        values = child_values
                    values.update(child_values)
                    longest = max(longest, sum([length for _, length in graph[node]]) + sum([length for _, length in graph[child]]) - length)
            if len(values) > len(min_nodes):
                min_nodes = values
            return values
        
        longest = 0
        min_nodes = set()
        dfs(0, -1)
        
        return [longest, len(min_nodes)]