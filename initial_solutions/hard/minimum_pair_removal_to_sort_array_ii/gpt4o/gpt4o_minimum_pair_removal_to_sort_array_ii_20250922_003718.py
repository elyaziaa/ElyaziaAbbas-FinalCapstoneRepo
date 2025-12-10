class Solution:
    def minimumPairRemoval(self, nums):
        operations = 0
        while True:
            n = len(nums)
            if n <= 1:
                break
            min_sum = float('inf')
            min_index = -1
            for i in range(n - 1):
                pair_sum = nums[i] + nums[i + 1]
                if pair_sum < min_sum:
                    min_sum = pair_sum
                    min_index = i
            nums[min_index] = min_sum
            nums.pop(min_index + 1)
            operations += 1
            if all(nums[i] <= nums[i + 1] for i in range(len(nums) - 1)):
                break
        return operations