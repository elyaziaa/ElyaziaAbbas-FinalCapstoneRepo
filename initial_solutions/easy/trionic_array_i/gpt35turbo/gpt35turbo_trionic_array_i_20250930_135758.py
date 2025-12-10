class Solution:
    def isTrionic(self, nums):
        n = len(nums)
        
        increasing = False
        decreasing = False
        
        for i in range(1, n):
            if nums[i] > nums[i-1]:
                if decreasing:
                    return True
                increasing = True
            elif nums[i] < nums[i-1]:
                if increasing:
                    decreasing = True
        
        return False