class Solution:
    def maxKDistinct(self, nums, k):
        distinct_nums = list(set(nums))
        distinct_nums.sort(reverse=True)
        return distinct_nums[:k]