class Solution:
    def maxXorSubsequences(self, nums):
        max_xor = 0
        for num in nums:
            max_xor |= num
        return max_xor