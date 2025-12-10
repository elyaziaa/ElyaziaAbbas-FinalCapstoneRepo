class Solution:
    def countPermutations(self, complexity):
        MOD = 10**9 + 7
        n = len(complexity)
        
        dp = [0] * n
        dp[0] = 1
        
        for i in range(1, n):
            for j in range(i):
                if complexity[j] < complexity[i]:
                    dp[i] = (dp[i] + dp[j]) % MOD
        
        return sum(dp) % MOD