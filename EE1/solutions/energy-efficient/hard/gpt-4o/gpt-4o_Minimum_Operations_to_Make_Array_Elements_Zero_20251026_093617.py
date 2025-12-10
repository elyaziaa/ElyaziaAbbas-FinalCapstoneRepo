class Solution:
    def solve(self, queries):
        def min_operations(l, r):
            operations = 0
            while l <= r:
                if r < 4:
                    break
                operations += 1
                r //= 4
            return operations

        total_operations = 0
        for l, r in queries:
            total_operations += min_operations(l, r)
        return total_operations
