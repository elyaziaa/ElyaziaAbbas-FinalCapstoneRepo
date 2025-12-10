class Solution:
    def transformArray(self, nums):
        count_zeros = sum(1 for num in nums if num % 2 == 0)
        return [0] * count_zeros + [1] * (len(nums) - count_zeros)