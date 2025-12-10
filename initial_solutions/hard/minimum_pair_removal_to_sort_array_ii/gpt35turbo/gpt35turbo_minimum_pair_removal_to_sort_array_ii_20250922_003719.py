class Solution:
    def minimumPairRemoval(self, nums):
        nums.sort()
        count = 0
        for i in range(1, len(nums)):
            if nums[i] < nums[i-1]:
                count += 1
        return count