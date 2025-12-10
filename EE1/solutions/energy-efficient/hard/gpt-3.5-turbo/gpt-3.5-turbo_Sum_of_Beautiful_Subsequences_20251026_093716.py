from math import gcd

class Solution:
    def solve(self, nums):
        MOD = 10**9 + 7
        n = len(nums)
        max_num = max(nums)
        
        beauty = [0] * (max_num + 1)
        
        for num in nums:
            beauty[num] += 1
        
        for i in range(1, max_num + 1):
            count = 0
            for j in range(i, max_num + 1, i):
                count += beauty[j]
            if count > 1:
                beauty[i] = i * count
        
        return sum(beauty) % MOD