class Solution:
    def minRemovals(self, nums, k):
        nums.sort()
        left, right = 0, len(nums) - 1
        result = 0
        
        while left < right:
            if nums[right] > k * nums[left]:
                result += 1
                right -= 1
            else:
                left += 1
        
        return result