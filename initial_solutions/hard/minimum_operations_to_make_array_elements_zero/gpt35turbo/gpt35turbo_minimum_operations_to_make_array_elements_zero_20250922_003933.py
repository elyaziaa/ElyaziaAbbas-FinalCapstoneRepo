class Solution:
    def minOperations(self, queries):
        total_operations = 0
        
        for query in queries:
            l, r = query
            total_operations += (r - l) // 4 + 1 if l % 4 != 0 else (r - l) // 4
        
        return total_operations