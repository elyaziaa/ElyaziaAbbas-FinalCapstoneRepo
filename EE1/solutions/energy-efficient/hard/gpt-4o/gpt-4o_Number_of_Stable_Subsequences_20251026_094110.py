class Solution:
    def solve(self, nums):
        MOD = 10**9 + 7
        n = len(nums)
        
        # dp[i][0] - number of stable subsequences ending at i with last element having even parity
        # dp[i][1] - number of stable subsequences ending at i with last element having odd parity
        dp = [[0, 0] for _ in range(n)]
        
        # Initialize the first element
        dp[0][nums[0] % 2] = 1
        
        for i in range(1, n):
            parity = nums[i] % 2
            # If current number is even
            if parity == 0:
                # Add subsequences ending with odd parity + new single element subsequence
                dp[i][0] = (dp[i-1][1] + 1) % MOD
                # Add subsequences ending with even parity
                dp[i][0] = (dp[i][0] + dp[i-1][0]) % MOD
            else:
                # If current number is odd
                # Add subsequences ending with even parity + new single element subsequence
                dp[i][1] = (dp[i-1][0] + 1) % MOD
                # Add subsequences ending with odd parity
                dp[i][1] = (dp[i][1] + dp[i-1][1]) % MOD
        
        # Sum all stable subsequences
        result = 0
        for i in range(n):
            result = (result + dp[i][0] + dp[i][1]) % MOD
        
        return result
