class Solution:
    def solve(self, nums):
        def is_prime(num):
            if num < 2:
                return False
            for i in range(2, int(num ** 0.5) + 1):
                if num % i == 0:
                    return False
            return True
        
        n = len(nums)
        primes = set()
        for i in range(2, max(nums) + 1):
            if is_prime(i):
                primes.add(i)
        
        dp = [float('inf')] * n
        dp[0] = 0
        
        for i in range(1, n):
            for j in range(i):
                if nums[j] in primes and nums[i] % nums[j] == 0:
                    dp[i] = min(dp[i], dp[j] + 1)
                else:
                    dp[i] = min(dp[i], dp[j] + abs(i - j))
        
        return dp[-1]