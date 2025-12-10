class Solution:
    def minimumIncrements(self, nums, target):
        nums.sort()
        target.sort()
        
        result = 0
        i = 0
        j = 0
        
        while i < len(nums) and j < len(target):
            if nums[i] < target[j]:
                i += 1
            elif nums[i] > target[j]:
                result += 1
                j += 1
            else:
                i += 1
                j += 1
        
        result += len(target) - j
        
        return result