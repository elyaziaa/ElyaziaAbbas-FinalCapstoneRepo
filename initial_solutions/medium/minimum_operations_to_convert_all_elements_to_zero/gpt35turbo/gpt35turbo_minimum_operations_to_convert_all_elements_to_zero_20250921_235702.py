class Solution:
    def minOperations(self, nums):
        count = 0
        while any(nums):
            min_num = min(num for num in nums if num > 0)
            for i in range(len(nums)):
                if nums[i] == min_num:
                    nums[i] = 0
            count += 1
        return count