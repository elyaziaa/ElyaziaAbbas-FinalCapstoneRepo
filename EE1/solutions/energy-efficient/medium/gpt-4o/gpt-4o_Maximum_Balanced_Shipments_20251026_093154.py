class Solution:
    def solve(self, nums):
        n = len(nums)
        max_shipments = 0
        i = 0
        
        while i < n:
            max_weight = nums[i]
            j = i
            while j < n and nums[j] >= max_weight:
                max_weight = max(max_weight, nums[j])
                j += 1
            
            if j < n and nums[j] < max_weight:
                max_shipments += 1
                i = j + 1
            else:
                i += 1
        
        return max_shipments
