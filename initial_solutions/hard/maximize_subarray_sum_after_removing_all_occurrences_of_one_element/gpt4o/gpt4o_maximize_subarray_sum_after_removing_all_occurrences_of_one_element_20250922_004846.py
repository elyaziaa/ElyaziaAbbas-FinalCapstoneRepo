class Solution:
    def maxSubarraySum(self, nums):
        from collections import defaultdict
        
        def kadane(arr):
            max_ending_here = max_so_far = arr[0]
            for x in arr[1:]:
                max_ending_here = max(x, max_ending_here + x)
                max_so_far = max(max_so_far, max_ending_here)
            return max_so_far
        
        original_max_sum = kadane(nums)
        
        element_count = defaultdict(int)
        for num in nums:
            element_count[num] += 1
        
        max_sum_after_removal = original_max_sum
        
        for x in element_count:
            if element_count[x] == len(nums):
                continue
            
            filtered_nums = [num for num in nums if num != x]
            max_sum_after_removal = max(max_sum_after_removal, kadane(filtered_nums))
        
        return max_sum_after_removal