class Solution:
    def countStableSubsequences(self, nums):
        MOD = 10**9 + 7
        n = len(nums)
        dp = [0] * 4
        for num in nums:
            dp_new = dp.copy()
            dp_new[num % 2] = sum(dp) % MOD
            dp_new[2] = (dp[2] + dp[1 - num % 2]) % MOD
            dp_new[3] = (dp[3] + dp[1 - num % 2]) % MOD
            dp = dp_new
        return sum(dp) % MOD