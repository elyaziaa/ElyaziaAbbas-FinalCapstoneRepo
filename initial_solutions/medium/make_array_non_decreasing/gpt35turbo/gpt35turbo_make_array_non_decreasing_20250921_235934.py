class Solution:
    def maximumPossibleSize(self, nums):
        n = len(nums)
        for i in range(1, n):
            if nums[i] < nums[i-1]:
                nums[i] = nums[i-1]
        return n