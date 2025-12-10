class Solution:
    def solve(self, complexity):
        n = len(complexity)
        mod = 10**9 + 7
        
        dp = [0] * n
        dp[0] = 1
        
        for i in range(1, n):
            for j in range(i):
                if complexity[j] < complexity[i]:
                    dp[i] = (dp[i] + dp[j]) % mod
        
        return sum(dp) % mod