class Solution:
    def maxLength(self, nums):
        from math import gcd
        
        def lcm(a, b):
            return a * b // gcd(a, b)
        
        n = len(nums)
        max_len = 0
        
        for i in range(n):
            current_gcd = nums[i]
            current_lcm = nums[i]
            current_prod = nums[i]
            
            for j in range(i, n):
                if j > i:
                    current_gcd = gcd(current_gcd, nums[j])
                    current_lcm = lcm(current_lcm, nums[j])
                    current_prod *= nums[j]
                
                if current_prod == current_lcm * current_gcd:
                    max_len = max(max_len, j - i + 1)
        
        return max_len