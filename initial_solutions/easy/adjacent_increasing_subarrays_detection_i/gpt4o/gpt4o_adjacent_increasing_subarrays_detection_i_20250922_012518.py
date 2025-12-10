class Solution:
    def hasIncreasingSubarrays(self, nums, k):
        n = len(nums)
        for i in range(n - 2 * k + 1):
            first_subarray = nums[i:i + k]
            second_subarray = nums[i + k:i + 2 * k]
            if all(first_subarray[j] < first_subarray[j + 1] for j in range(k - 1)) and \
               all(second_subarray[j] < second_subarray[j + 1] for j in range(k - 1)):
                return True
        return False