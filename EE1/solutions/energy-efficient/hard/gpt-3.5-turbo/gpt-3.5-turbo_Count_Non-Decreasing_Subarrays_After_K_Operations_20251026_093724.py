class Solution:
    def solve(self, nums, k):
        n = len(nums)
        count = 0
        left = 0
        right = 0
        window_sum = 0
        
        while right < n:
            window_sum += nums[right]
            while window_sum > nums[right] * (right - left + 1) + k:
                window_sum -= nums[left]
                left += 1
            count += right - left + 1
            right += 1
        
        return count