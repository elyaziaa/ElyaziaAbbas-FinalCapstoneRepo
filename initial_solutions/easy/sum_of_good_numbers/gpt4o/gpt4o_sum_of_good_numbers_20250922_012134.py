class Solution:
    def sumOfGoodNumbers(self, nums, k):
        total_sum = 0
        n = len(nums)
        for i in range(n):
            left_index = i - k
            right_index = i + k
            is_good = True
            if left_index >= 0 and nums[i] <= nums[left_index]:
                is_good = False
            if right_index < n and nums[i] <= nums[right_index]:
                is_good = False
            if is_good:
                total_sum += nums[i]
        return total_sum