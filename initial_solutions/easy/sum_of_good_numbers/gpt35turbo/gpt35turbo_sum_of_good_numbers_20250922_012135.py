class Solution:
    def sumOfGoodNumbers(self, nums, k: int):
        good_sum = 0
        for i in range(len(nums)):
            is_good = True
            for j in range(max(0, i - k), min(len(nums), i + k + 1)):
                if i != j and nums[i] <= nums[j]:
                    is_good = False
                    break
            if is_good:
                good_sum += nums[i]
        return good_sum