class Solution:
    from math import gcd

    def solve(self, nums):
        
        def prod(arr):
            result = 1
            for num in arr:
                result *= num
            return result
        
        def lcm(a, b):
            return abs(a*b) // gcd(a, b) if a and b else 0
        
        def is_product_equivalent(arr):
            return prod(arr) == lcm(arr[0], arr[1]) * gcd(arr[0], arr[1])
        
        max_len = 0
        for i in range(len(nums)):
            for j in range(i+1, len(nums)+1):
                if is_product_equivalent(nums[i:j]):
                    max_len = max(max_len, j-i)
        
        return max_len