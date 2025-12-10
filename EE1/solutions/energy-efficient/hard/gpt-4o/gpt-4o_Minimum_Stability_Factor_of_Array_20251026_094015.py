
from math import gcd
from collections import defaultdict

class Solution:
    def solve(self, nums, maxC):
        n = len(nums)
        
        def max_stable_length():
            max_len = 0
            gcd_count = defaultdict(int)
            
            left = 0
            for right in range(n):
                gcd_count[nums[right]] += 1
                
                while len(gcd_count) > 1:
                    gcd_count[nums[left]] -= 1
                    if gcd_count[nums[left]] == 0:
                        del gcd_count[nums[left]]
                    left += 1
                
                max_len = max(max_len, right - left + 1)
            
            return max_len
        
        max_stable = max_stable_length()
        
        if max_stable <= maxC:
            return 1
        
        return max_stable - maxC

