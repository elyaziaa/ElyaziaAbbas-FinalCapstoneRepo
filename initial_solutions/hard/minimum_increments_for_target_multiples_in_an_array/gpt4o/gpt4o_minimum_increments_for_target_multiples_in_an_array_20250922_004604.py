class Solution:
    def minimumIncrements(self, nums, target):
        def min_operations_to_multiple(num, t):
            if num % t == 0:
                return 0
            return t - (num % t)
        
        min_operations = 0
        for t in target:
            min_op_for_t = float('inf')
            for num in nums:
                min_op_for_t = min(min_op_for_t, min_operations_to_multiple(num, t))
            min_operations += min_op_for_t
        return min_operations