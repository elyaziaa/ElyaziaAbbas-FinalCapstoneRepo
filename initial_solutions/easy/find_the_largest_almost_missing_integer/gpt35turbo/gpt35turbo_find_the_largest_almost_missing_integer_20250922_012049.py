class Solution:
    def largestInteger(self, nums, k: int):
        largest_almost_missing = -1
        for num in nums:
            count = 0
            for i in range(len(nums) - k + 1):
                if num in nums[i:i+k]:
                    count += 1
            if count == 1:
                largest_almost_missing = max(largest_almost_missing, num)
        return largest_almost_missing