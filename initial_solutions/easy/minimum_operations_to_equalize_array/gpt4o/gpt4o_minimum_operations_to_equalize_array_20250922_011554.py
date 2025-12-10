class Solution:
    def minOperations(self, nums):
        n = len(nums)
        if n == 1:
            return 0
        
        min_ops = float('inf')
        
        for i in range(n):
            current_and = nums[i]
            for j in range(i, n):
                current_and &= nums[j]
                if current_and == 0:
                    min_ops = min(min_ops, j - i + 1)
                    break
        
        return min_ops if min_ops != float('inf') else 0