class Solution:
    def minOperations(self, nums, target):
        diff = sum(nums) - sum(target)
        if diff < 0:
            return -1
        
        nums.sort(reverse=True)
        target.sort(reverse=True)
        
        i, j, res = 0, 0, 0
        while i < len(nums) and j < len(target):
            if nums[i] - target[j] == diff:
                i += 1
                j += 1
            elif nums[i] - target[j] > diff:
                i += 1
            else:
                diff -= nums[i] - target[j]
                j += 1
            res += 1
        
        return res if diff == 0 else -1