class Solution:
    def solve(self, nums):
        nums.sort()
        n = len(nums)
        sum_medians = 0
        for i in range(n // 3):
            sum_medians += nums[n - 2 - 3 * i]
        return sum_medians
