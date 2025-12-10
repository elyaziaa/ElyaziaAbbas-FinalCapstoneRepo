class Solution:
    def minimumOperations(self, nums):
        count = 0
        while len(nums) > 0:
            unique_nums = set(nums)
            if len(unique_nums) == len(nums):
                break
            else:
                count += 1
                nums = nums[3:]
        return count