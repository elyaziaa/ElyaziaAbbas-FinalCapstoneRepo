class Solution:
    def maxProduct(self, nums):
        n = len(nums)
        max_product = 0
        bit_masks = [0] * n
        
        for i in range(n):
            num = nums[i]
            bit_mask = 0
            while num > 0:
                bit_mask |= (1 << (num.bit_length() - 1))
                num -= (1 << (num.bit_length() - 1))
            bit_masks[i] = bit_mask
        
        for i in range(n):
            for j in range(i + 1, n):
                if bit_masks[i] & bit_masks[j] == 0:
                    max_product = max(max_product, nums[i] * nums[j])
        
        return max_product