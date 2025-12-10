class Solution:
    def maximumMedianSum(self, nums):
        nums.sort()
        n = len(nums)
        k = n // 2
        res = 0
        for i in range(k, n, 2):
            res += nums[i]
        return res