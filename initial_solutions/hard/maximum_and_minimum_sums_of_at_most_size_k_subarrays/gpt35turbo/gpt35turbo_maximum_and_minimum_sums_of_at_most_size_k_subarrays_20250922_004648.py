class Solution:
    def minMaxSubarraySum(self, nums, k: int):
        n = len(nums)
        result = 0
        
        for i in range(n):
            min_val = float('inf')
            max_val = float('-inf')
            
            for j in range(i, min(i+k, n)):
                min_val = min(min_val, nums[j])
                max_val = max(max_val, nums[j])
                
                result += min_val + max_val
        
        return result