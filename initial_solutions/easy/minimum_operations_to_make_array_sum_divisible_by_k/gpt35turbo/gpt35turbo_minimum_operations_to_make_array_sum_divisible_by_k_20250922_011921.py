class Solution:
    def minOperations(self, nums, k: int):
        target = sum(nums) % k
        if target == 0:
            return 0
        
        prefix_sum = {0: -1}
        current_sum = 0
        min_operations = float('inf')
        
        for i, num in enumerate(nums):
            current_sum += num
            mod = current_sum % k
            diff = (current_sum - target) % k
            
            if diff in prefix_sum:
                min_operations = min(min_operations, i - prefix_sum[diff])
            
            prefix_sum[mod] = i
        
        return min_operations if min_operations != float('inf') else -1