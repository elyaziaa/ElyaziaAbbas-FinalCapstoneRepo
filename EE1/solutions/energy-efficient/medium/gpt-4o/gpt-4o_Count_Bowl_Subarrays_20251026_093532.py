class Solution:
    def solve(self, nums):
        n = len(nums)
        count = 0
        
        for l in range(n - 2):
            max_in_between = nums[l + 1]
            for r in range(l + 2, n):
                max_in_between = max(max_in_between, nums[r - 1])
                if min(nums[l], nums[r]) > max_in_between:
                    count += 1
        
        return count
