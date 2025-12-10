class Solution:
    def minOperations(self, queries):
        def min_operations_for_range(l, r):
            operations = 0
            while l <= r:
                if l == 0:
                    break
                l, r = l // 4, r // 4
                operations += 1
            return operations

        total_operations = 0
        for l, r in queries:
            total_operations += min_operations_for_range(l, r)
        
        return total_operations