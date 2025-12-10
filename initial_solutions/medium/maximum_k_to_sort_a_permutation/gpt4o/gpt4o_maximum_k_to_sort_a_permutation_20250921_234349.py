class Solution:
    def sortPermutation(self, nums):
        n = len(nums)
        if nums == sorted(nums):
            return 0
        
        max_k = 0
        for i in range(n):
            for j in range(i + 1, n):
                if nums[i] > nums[j]:
                    max_k = max(max_k, nums[i] & nums[j])
        
        return max_k