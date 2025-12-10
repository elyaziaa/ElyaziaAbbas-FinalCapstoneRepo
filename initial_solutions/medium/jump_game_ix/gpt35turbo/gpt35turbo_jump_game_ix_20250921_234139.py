class Solution:
    def maxValue(self, nums):
        n = len(nums)
        ans = [0] * n
        
        for i in range(n-1, -1, -1):
            ans[i] = nums[i]
            if i+1 < n and nums[i] > nums[i+1]:
                ans[i] = max(ans[i], ans[i+1])
            if i-1 >= 0 and nums[i] > nums[i-1]:
                ans[i] = max(ans[i], ans[i-1])
        
        return ans