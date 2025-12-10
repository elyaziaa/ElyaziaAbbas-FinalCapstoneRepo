class Solution:
    def solve(self, nums):
        n = len(nums)
        if n <= 1:
            return 0
        
        operations = 0
        i = 0
        
        while i < len(nums) - 1:
            if nums[i] > nums[i + 1]:
                nums[i] = nums[i] + nums[i + 1]
                nums.pop(i + 1)
                operations += 1
                i = max(0, i - 1)
            else:
                i += 1
        
        return operations
