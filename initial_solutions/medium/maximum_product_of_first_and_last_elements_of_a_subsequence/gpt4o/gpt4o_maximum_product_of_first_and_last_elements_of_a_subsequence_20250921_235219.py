class Solution:
    def maximumProduct(self, nums, m):
        nums.sort()
        max_product = float('-inf')
        
        for i in range(m):
            first = nums[i]
            last = nums[m - 1 - i]
            max_product = max(max_product, first * last)
        
        return max_product