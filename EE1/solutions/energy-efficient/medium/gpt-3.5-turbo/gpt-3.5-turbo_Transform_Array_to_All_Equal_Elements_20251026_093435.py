class Solution:
    def canMakeEqual(self, nums, k):
        n = len(nums)
        diff = 0
        for i in range(n - 1):
            if nums[i] != nums[i + 1]:
                diff += 1
        
        return diff <= 2 * k