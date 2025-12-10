class Solution:
    def countNumbers(self, l: str, r: str, b: int):
        MOD = 10**9 + 7
        
        def countNonDecreasing(num_str):
            n = len(num_str)
            dp = [[0] * b for _ in range(n + 1)]
            dp[0] = [1] * b
            
            for i in range(1, n + 1):
                for j in range(b):
                    for k in range(j, b):
                        dp[i][k] = (dp[i][k] + dp[i-1][j]) % MOD
            
            count = sum(dp[n])
            return count
        
        l_count = countNonDecreasing(l)
        r_count = countNonDecreasing(r)
        
        result = (r_count - l_count) % MOD
        return result