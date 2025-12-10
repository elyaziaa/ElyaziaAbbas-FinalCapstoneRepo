class Solution:
    def minOperations(self, nums, k):
        total_sum = sum(nums)
        remainder = total_sum % k
        if remainder == 0:
            return 0
        
        min_operations = float('inf')
        for num in nums:
            mod = num % k
            if mod >= remainder:
                min_operations = min(min_operations, remainder)
            else:
                min_operations = min(min_operations, mod + k - remainder)
        
        return min_operations if min_operations != float('inf') else 0