class Solution:
    def minBitwiseArray(self, nums):
        ans = []
        for num in nums:
            if num % 4 == 3:
                ans.append(num - 1)
            else:
                ans.append(-1)
        return ans