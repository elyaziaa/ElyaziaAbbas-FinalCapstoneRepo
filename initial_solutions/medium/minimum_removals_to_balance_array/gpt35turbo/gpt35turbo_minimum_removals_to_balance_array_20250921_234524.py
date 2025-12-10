class Solution:
    def minRemoval(self, nums, k: int):
        nums.sort()
        n = len(nums)
        min_removals = n
        
        for i in range(n):
            for j in range(i, n):
                if nums[j] <= nums[i] * k:
                    min_removals = min(min_removals, n - (j - i + 1))
        
        return min_removals