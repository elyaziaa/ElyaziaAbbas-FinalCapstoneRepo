class Solution:
    def solve(self, queries):
        total_ops = 0
        
        for query in queries:
            l, r = query
            total_ops += (r - l + 1) // 4
        
        return total_ops