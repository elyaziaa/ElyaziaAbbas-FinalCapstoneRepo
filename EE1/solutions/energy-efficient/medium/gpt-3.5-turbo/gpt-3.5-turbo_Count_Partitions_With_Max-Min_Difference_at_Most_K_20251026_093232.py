class Solution:
    def solve(self, nums, k):
        MOD = 10**9 + 7
        
        n = len(nums)
        dp = [0] * n
        count = [0] * n
        count[nums[0]] = 1
        dp[0] = 1
        
        for i in range(1, n):
            count[nums[i]] += 1
            dp[i] = (dp[i-1] * 2) % MOD
            for j in range(i-1, -1, -1):
                if abs(nums[i] - nums[j]) <= k:
                    dp[i] = (dp[i] + dp[j-1]) % MOD
                else:
                    break
            dp[i] = (dp[i] + 1) % MOD
        
        return dp[n-1] % MOD