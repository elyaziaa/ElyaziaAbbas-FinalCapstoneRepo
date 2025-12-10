class Solution:
    def bowlSubarrays(self, nums):
        count = 0
        for i in range(len(nums) - 2):
            for j in range(i + 2, len(nums)):
                if min(nums[i], nums[j]) > max(nums[i + 1:j]):
                    count += 1
        return count