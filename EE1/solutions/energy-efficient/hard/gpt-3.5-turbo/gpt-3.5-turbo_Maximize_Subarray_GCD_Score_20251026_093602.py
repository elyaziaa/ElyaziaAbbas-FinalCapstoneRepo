from math import gcd

class Solution:
    def solve(self, nums, k):
        n = len(nums)
        prefix_gcd = [0] * (n + 1)
        for i in range(n):
            prefix_gcd[i + 1] = gcd(prefix_gcd[i], nums[i])
        
        res = 0
        for i in range(n):
            for j in range(i, n):
                subarray_gcd = gcd(prefix_gcd[j + 1], nums[j])
                length = j - i + 1
                res = max(res, subarray_gcd * length)
        
        return res