class Solution:
    def solve(self, nums):
        n = len(nums)
        
        increasing = [False] * n
        decreasing = [False] * n
        
        min_val = float('inf')
        for i in range(n):
            if nums[i] > min_val:
                increasing[i] = True
            min_val = min(min_val, nums[i])
        
        max_val = float('-inf')
        for i in range(n-1, -1, -1):
            if nums[i] < max_val:
                decreasing[i] = True
            max_val = max(max_val, nums[i])
        
        for i in range(1, n-1):
            if increasing[i-1] and decreasing[i] and increasing[i+1]:
                return True
        
        return False