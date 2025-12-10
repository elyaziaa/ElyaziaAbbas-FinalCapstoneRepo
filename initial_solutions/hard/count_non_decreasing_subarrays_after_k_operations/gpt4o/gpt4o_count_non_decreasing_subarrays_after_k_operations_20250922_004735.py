class Solution:
    def countNonDecreasingSubarrays(self, nums, k):
        n = len(nums)
        total_subarrays = n * (n + 1) // 2
        non_decreasing_count = 0
        
        left = 0
        while left < n:
            right = left
            current_k = k
            while right < n - 1 and (nums[right] <= nums[right + 1] or current_k > 0):
                if nums[right] > nums[right + 1]:
                    current_k -= nums[right] - nums[right + 1]
                right += 1
            non_decreasing_count += (right - left + 1) * (right - left) // 2
            left += 1
        
        return total_subarrays - non_decreasing_count