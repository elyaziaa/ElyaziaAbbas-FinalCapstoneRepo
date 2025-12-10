class Solution:
    def subtreeInversionSum(self, edges, nums, k: int):
        def dfs(node, parent, distance):
            nonlocal total_sum
            
            if distance > k:
                nums[node] *= -1
            
            total_sum += nums[node]
            
            for child in graph[node]:
                if child != parent:
                    dfs(child, node, distance + 1)
        
        graph = {i: [] for i in range(len(nums))}
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        total_sum = 0
        dfs(0, -1, 0)
        
        return total_sum