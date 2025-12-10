class Solution:
    def maxTotalValue(self, nums, k):
        import heapq
        
        n = len(nums)
        subarray_values = []
        
        for i in range(n):
            max_val = nums[i]
            min_val = nums[i]
            for j in range(i, n):
                max_val = max(max_val, nums[j])
                min_val = min(min_val, nums[j])
                value = max_val - min_val
                subarray_values.append(value)
        
        subarray_values.sort(reverse=True)
        
        return sum(subarray_values[:k])