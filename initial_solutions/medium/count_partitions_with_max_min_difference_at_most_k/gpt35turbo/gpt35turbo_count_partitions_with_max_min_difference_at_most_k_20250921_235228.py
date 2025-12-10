class Solution:
    def countPartitions(self, nums, k: int):
        MOD = 10**9 + 7
        
        n = len(nums)
        dp = [0] * n
        prefix = [0] * (n + 1)
        prefix[1] = 1
        
        for i in range(1, n + 1):
            for j in range(i - 1, -1, -1):
                if nums[i - 1] - nums[j] <= k:
                    dp[i - 1] = (dp[i - 1] + prefix[j + 1]) % MOD
            prefix[i + 1] = (prefix[i] + dp[i]) % MOD
        
        return prefix[n]