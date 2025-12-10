class Solution:
    def maxKDistinct(self, nums, k: int):
        nums.sort(reverse=True)
        return nums[:k]