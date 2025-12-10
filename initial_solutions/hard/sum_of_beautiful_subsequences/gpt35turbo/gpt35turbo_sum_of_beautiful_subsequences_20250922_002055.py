class Solution:
    def totalBeauty(self, nums):
        mod = 10**9 + 7
        
        def gcd(a, b):
            while b:
                a, b = b, a % b
            return a
        
        def count_increasing_subsequences(arr):
            n = len(arr)
            dp = [1] * n
            for i in range(n):
                for j in range(i):
                    if arr[i] > arr[j]:
                        dp[i] += dp[j]
            return sum(dp)
        
        total_beauty = 0
        for g in range(1, max(nums) + 1):
            count = count_increasing_subsequences(nums)
            total_beauty += g * count
            total_beauty %= mod
        
        return total_beauty