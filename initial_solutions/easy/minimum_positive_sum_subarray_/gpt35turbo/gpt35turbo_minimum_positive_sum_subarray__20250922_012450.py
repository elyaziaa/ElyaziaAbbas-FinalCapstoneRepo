class Solution:
    def minimumSumSubarray(self, nums, l: int, r: int):
        n = len(nums)
        min_sum = float('inf')
        
        for i in range(n):
            for j in range(i + l, min(i + r + 1, n) + 1):
                subarray_sum = sum(nums[i:j])
                if subarray_sum > 0:
                    min_sum = min(min_sum, subarray_sum)
        
        return min_sum if min_sum != float('inf') else -1