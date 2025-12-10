class Solution:
    def evenNumberBitwiseORs(self, nums):
        result = 0
        for num in nums:
            if num & 1 == 0:
                result |= num
        return result