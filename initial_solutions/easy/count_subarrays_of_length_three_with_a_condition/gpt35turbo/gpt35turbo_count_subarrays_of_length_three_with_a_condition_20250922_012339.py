class Solution:
    def countSubarrays(self, nums):
        count = 0
        for i in range(len(nums) - 2):
            for j in range(i + 2, len(nums)):
                if nums[i] + nums[j] == 2 * nums[i + 1]:
                    count += 1
        return count