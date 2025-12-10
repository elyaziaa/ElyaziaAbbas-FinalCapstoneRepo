class Solution:
    def solve(self, nums):
        nums.sort()
        n = len(nums)
        res = 0
        for i in range(n // 3):
            res += nums[n - 2 - 2 * i]
        return res