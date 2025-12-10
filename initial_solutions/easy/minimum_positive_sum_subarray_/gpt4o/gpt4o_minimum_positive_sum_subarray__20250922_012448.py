class Solution:
    def minimumSumSubarray(self, nums, l, r):
        n = len(nums)
        min_positive_sum = float('inf')
        
        for size in range(l, r + 1):
            current_sum = sum(nums[:size])
            if current_sum > 0:
                min_positive_sum = min(min_positive_sum, current_sum)
            
            for i in range(size, n):
                current_sum += nums[i] - nums[i - size]
                if current_sum > 0:
                    min_positive_sum = min(min_positive_sum, current_sum)
        
        return min_positive_sum if min_positive_sum != float('inf') else -1