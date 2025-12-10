class Solution:
    def countGoodArrays(self, n, m, k):
        MOD = 10**9 + 7

        def mod_inv(x, mod):
            return pow(x, mod - 2, mod)

        fact = [1] * (n + 1)
        for i in range(2, n + 1):
            fact[i] = fact[i - 1] * i % MOD

        def comb(n, k):
            if k > n or k < 0:
                return 0
            return fact[n] * mod_inv(fact[k], MOD) % MOD * mod_inv(fact[n - k], MOD) % MOD

        dp = [[0] * (k + 1) for _ in range(n + 1)]
        dp[1][0] = m

        for i in range(2, n + 1):
            for j in range(k + 1):
                dp[i][j] = dp[i - 1][j] * (m - 1) % MOD
                if j > 0:
                    dp[i][j] = (dp[i][j] + dp[i - 1][j - 1]) % MOD

        return dp[n][k]