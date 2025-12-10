
class Solution:
    def solve(self, nums):
        def max_subarray_sum(arr):
            max_sum = float('-inf')
            current_sum = 0
            for num in arr:
                current_sum = max(num, current_sum + num)
                max_sum = max(max_sum, current_sum)
            return max_sum

        original_max_sum = max_subarray_sum(nums)
        element_count = {}
        for num in nums:
            if num in element_count:
                element_count[num] += 1
            else:
                element_count[num] = 1

        max_sum_after_removal = original_max_sum
        for num in element_count:
            if element_count[num] < len(nums):
                filtered_nums = [x for x in nums if x != num]
                max_sum_after_removal = max(max_sum_after_removal, max_subarray_sum(filtered_nums))

        return max_sum_after_removal
