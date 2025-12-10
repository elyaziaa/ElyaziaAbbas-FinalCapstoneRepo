class Solution:
    def minOperations(self, nums, k):
        target = sum(nums) % k
        if target == 0:
            return 0
        
        prefix_sum = {0: -1}
        curr_sum = 0
        min_ops = float('inf')
        
        for i, num in enumerate(nums):
            curr_sum += num
            mod = curr_sum % k
            diff = (curr_sum - target) % k
            
            if diff in prefix_sum:
                min_ops = min(min_ops, i - prefix_sum[diff])
            
            prefix_sum[mod] = i
        
        return min_ops if min_ops != float('inf') else -1