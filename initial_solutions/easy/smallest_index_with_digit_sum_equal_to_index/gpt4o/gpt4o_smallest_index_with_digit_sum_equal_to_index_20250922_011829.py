class Solution:
    def smallestIndex(self, nums):
        for i in range(len(nums)):
            if sum(int(digit) for digit in str(nums[i])) == i:
                return i
        return -1