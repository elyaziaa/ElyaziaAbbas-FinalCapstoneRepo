class Solution:
    def hasIncreasingSubarrays(self, nums, k: int):
        for i in range(len(nums) - 2*k + 1):
            if nums[i+k-1] > nums[i+k-2] and nums[i+k] > nums[i+k-1]:
                return True
        return False