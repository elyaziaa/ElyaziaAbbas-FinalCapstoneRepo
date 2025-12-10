class Solution:
    def solve(self, nums, k):
        n = len(nums)
        total_subarrays = n * (n + 1) // 2
        non_decreasing_subarrays = 0
        
        start = 0
        while start < n:
            end = start
            while end < n - 1 and nums[end] <= nums[end + 1]:
                end += 1
            length = end - start + 1
            non_decreasing_subarrays += length * (length + 1) // 2
            start = end + 1
        
        return non_decreasing_subarrays
