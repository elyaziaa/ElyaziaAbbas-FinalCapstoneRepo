class Solution:
    def minimumPairRemoval(self, nums):
        count = 0
        while True:
            min_sum = float('inf')
            min_index = -1
            for i in range(len(nums) - 1):
                if nums[i] + nums[i + 1] < min_sum:
                    min_sum = nums[i] + nums[i + 1]
                    min_index = i
            if min_index == -1:
                break
            nums[min_index] = min_sum
            nums.pop(min_index + 1)
            count += 1
        return count