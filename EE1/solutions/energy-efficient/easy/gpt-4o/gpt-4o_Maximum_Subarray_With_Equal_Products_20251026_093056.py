from math import gcd

class Solution:
    def solve(self, nums):
        def lcm(a, b):
            return a * b // gcd(a, b)
        
        n = len(nums)
        max_len = 0
        
        for i in range(n):
            prod = 1
            current_gcd = nums[i]
            current_lcm = nums[i]
            for j in range(i, n):
                prod *= nums[j]
                current_gcd = gcd(current_gcd, nums[j])
                current_lcm = lcm(current_lcm, nums[j])
                
                if prod == current_gcd * current_lcm:
                    max_len = max(max_len, j - i + 1)
        
        return max_len
