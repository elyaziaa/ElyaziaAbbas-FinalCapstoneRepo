class Solution:
    def subarraySum(self, nums):
        total_sum = 0
        n = len(nums)
        
        for i in range(n):
            start = max(0, i - nums[i] + 1)
            total_sum += sum(nums[start:i+1])
        
        return total_sum