from math import gcd
from collections import defaultdict

class Solution:
    def solve(self, nums):
        MOD = 10**9 + 7
        n = len(nums)
        
        # dp[g] will store the number of increasing subsequences with GCD exactly g
        dp = defaultdict(int)
        
        # Iterate over each number in nums
        for num in nums:
            # Create a temporary dictionary to store new subsequences ending with current num
            new_dp = defaultdict(int)
            
            # For each existing GCD in dp, calculate new GCDs with current num
            for g in dp:
                new_gcd = gcd(g, num)
                new_dp[new_gcd] = (new_dp[new_gcd] + dp[g]) % MOD
            
            # Include the subsequence consisting of the current number itself
            new_dp[num] = (new_dp[num] + 1) % MOD
            
            # Merge new_dp into dp
            for g in new_dp:
                dp[g] = (dp[g] + new_dp[g]) % MOD
        
        # Calculate the total beauty sum
        total_beauty = 0
        for g in dp:
            total_beauty = (total_beauty + g * dp[g]) % MOD
        
        return total_beauty
