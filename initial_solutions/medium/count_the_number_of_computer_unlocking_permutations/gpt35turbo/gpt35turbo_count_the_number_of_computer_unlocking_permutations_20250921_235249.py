class Solution:
    def countPermutations(self, complexity):
        MOD = 10**9 + 7
        n = len(complexity)
        dp = [1] + [0] * (n - 1)
        
        for i in range(1, n):
            dp[i] = sum(dp[j] for j in range(i) if complexity[j] < complexity[i]) % MOD
        
        return dp[-1] % MOD