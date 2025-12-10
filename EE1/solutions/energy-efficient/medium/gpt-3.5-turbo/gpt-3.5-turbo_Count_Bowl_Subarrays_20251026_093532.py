class Solution:
    def solve(self, nums):
        count = 0
        n = len(nums)
        
        for i in range(1, n-1):
            left_min = min(nums[i-1], nums[i])
            right_min = min(nums[i], nums[i+1])
            max_between = max(nums[i-1], nums[i+1])
            
            if min(left_min, right_min) > max_between:
                count += 1
        
        return count