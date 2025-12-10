class Solution:
    def isTrionic(self, nums):
        n = len(nums)
        
        for p in range(1, n-1):
            for q in range(p+1, n-1):
                if nums[p-1] < nums[p] and nums[p] > nums[q] and nums[q] < nums[q+1]:
                    return True
        
        return False