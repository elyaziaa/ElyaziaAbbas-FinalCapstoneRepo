class Solution:
    def canPartition(self, nums, target):
        total_product = 1
        for num in nums:
            total_product *= num
        
        if total_product % target != 0:
            return False
        
        subset_product = total_product // target
        
        def backtrack(index, product):
            if product == subset_product:
                return True
            if product > subset_product:
                return False
            
            for i in range(index, len(nums)):
                if backtrack(i + 1, product * nums[i]):
                    return True
            
            return False
        
        return backtrack(0, 1)