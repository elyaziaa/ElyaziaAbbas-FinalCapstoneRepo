class Solution:
    def maximumProduct(self, nums, m):
        nums.sort()
        n = len(nums)
        max_product = float('-inf')
        
        for i in range(m):
            product = nums[i] * nums[n - m + i]
            max_product = max(max_product, product)
        
        return max_product