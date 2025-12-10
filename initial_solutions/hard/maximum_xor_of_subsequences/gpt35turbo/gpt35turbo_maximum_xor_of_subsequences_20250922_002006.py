class Solution:
    def maxXorSubsequences(self, nums):
        result = 0
        for i in range(1, len(nums)):
            for j in range(i, len(nums)):
                result = max(result, nums[i-1] ^ nums[j])
        return result