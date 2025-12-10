class Solution:
    def countStableSubsequences(self, nums):
        MOD = 10**9 + 7
        n = len(nums)
        
        # dp[i][0] = number of stable subsequences ending at i with last element having odd parity
        # dp[i][1] = number of stable subsequences ending at i with last element having even parity
        dp = [[0, 0] for _ in range(n)]
        
        # Initialize the first element
        if nums[0] % 2 == 0:
            dp[0][1] = 1
        else:
            dp[0][0] = 1
        
        for i in range(1, n):
            if nums[i] % 2 == 0:
                # Current number is even
                dp[i][1] = (1 + dp[i-1][0] + dp[i-1][1]) % MOD
                if i >= 2 and nums[i-1] % 2 == 0 and nums[i-2] % 2 == 0:
                    dp[i][1] = (dp[i][1] - dp[i-2][1] + MOD) % MOD
            else:
                # Current number is odd
                dp[i][0] = (1 + dp[i-1][0] + dp[i-1][1]) % MOD
                if i >= 2 and nums[i-1] % 2 == 1 and nums[i-2] % 2 == 1:
                    dp[i][0] = (dp[i][0] - dp[i-2][0] + MOD) % MOD
        
        # Sum up all stable subsequences
        result = 0
        for i in range(n):
            result = (result + dp[i][0] + dp[i][1]) % MOD
        
        return result