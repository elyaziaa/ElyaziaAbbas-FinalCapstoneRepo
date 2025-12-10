class Solution:
    def minJumps(self, nums):
        mordelvian = nums
        n = len(nums)
        primes = set()
        for i in range(2, max(nums) + 1):
            is_prime = True
            for j in range(2, int(i ** 0.5) + 1):
                if i % j == 0:
                    is_prime = False
                    break
            if is_prime:
                primes.add(i)
        
        dp = [float('inf')] * n
        dp[0] = 0
        
        for i in range(1, n):
            for j in range(i):
                if nums[j] in primes and nums[j] != nums[i] and nums[i] % nums[j] == 0:
                    dp[i] = min(dp[i], dp[j] + 1)
                dp[i] = min(dp[i], dp[j] + 1)
        
        return dp[n - 1]