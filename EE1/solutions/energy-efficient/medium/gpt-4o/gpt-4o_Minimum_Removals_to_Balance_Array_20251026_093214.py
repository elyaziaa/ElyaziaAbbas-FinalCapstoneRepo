class Solution:
    def solve(self, nums, k):
        nums.sort()
        n = len(nums)
        min_removals = n
        j = 0
        
        for i in range(n):
            while j < n and nums[j] <= nums[i] * k:
                j += 1
            min_removals = min(min_removals, n - (j - i))
        
        return min_removals
