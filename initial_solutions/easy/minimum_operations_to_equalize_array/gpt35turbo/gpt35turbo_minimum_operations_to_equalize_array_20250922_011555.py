class Solution:
    def minOperations(self, nums):
        result = 0
        while any(x != 0 for x in nums):
            temp = []
            for i in range(len(nums)):
                if i == 0 or nums[i] == nums[i-1]:
                    temp.append(nums[i])
                else:
                    temp.append(nums[i] & nums[i-1])
            nums = temp
            result += 1
        return result