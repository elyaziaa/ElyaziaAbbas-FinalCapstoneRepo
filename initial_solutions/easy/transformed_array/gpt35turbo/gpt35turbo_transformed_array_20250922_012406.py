class Solution:
    def constructTransformedArray(self, nums):
        n = len(nums)
        result = [0] * n
        
        for i in range(n):
            if nums[i] > 0:
                result[i] = (i + nums[i]) % n
            elif nums[i] < 0:
                result[i] = (i + nums[i]) % n
        
        return [nums[result[i]] if nums[i] != 0 else 0 for i in range(n)]