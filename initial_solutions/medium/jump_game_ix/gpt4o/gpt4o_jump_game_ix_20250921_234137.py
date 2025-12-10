class Solution:
    def maxValue(self, nums):
        n = len(nums)
        ans = nums[:]
        
        next_greater = [-1] * n
        next_smaller = [-1] * n
        
        stack = []
        for i in range(n):
            while stack and nums[stack[-1]] < nums[i]:
                next_greater[stack.pop()] = i
            stack.append(i)
        
        stack = []
        for i in range(n-1, -1, -1):
            while stack and nums[stack[-1]] < nums[i]:
                next_smaller[stack.pop()] = i
            stack.append(i)
        
        def dfs(i):
            if ans[i] != nums[i]:
                return ans[i]
            if next_greater[i] != -1:
                ans[i] = max(ans[i], dfs(next_greater[i]))
            if next_smaller[i] != -1:
                ans[i] = max(ans[i], dfs(next_smaller[i]))
            return ans[i]
        
        for i in range(n):
            dfs(i)
        
        return ans