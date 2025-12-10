class Solution:
    def pathExistenceQueries(self, n, nums, maxDiff, queries):
        def can_reach(u, v):
            return abs(nums[u] - nums[v]) <= maxDiff
        
        result = []
        for u, v in queries:
            result.append(can_reach(u, v))
        
        return result