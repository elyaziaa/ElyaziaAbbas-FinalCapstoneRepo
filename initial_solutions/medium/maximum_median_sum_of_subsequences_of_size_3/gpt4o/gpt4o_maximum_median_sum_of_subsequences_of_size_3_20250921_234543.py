class Solution:
    def maximumMedianSum(self, nums):
        nums.sort()
        n = len(nums) // 3
        sum_medians = 0
        for i in range(n):
            sum_medians += nums[2 * n + i]
        return sum_medians