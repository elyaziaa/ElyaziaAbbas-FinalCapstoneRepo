class Solution:
    def solve(self, nums):
        max_k = 0
        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                k = nums[i] & nums[j]
                if k > max_k:
                    max_k = k
        return max_k