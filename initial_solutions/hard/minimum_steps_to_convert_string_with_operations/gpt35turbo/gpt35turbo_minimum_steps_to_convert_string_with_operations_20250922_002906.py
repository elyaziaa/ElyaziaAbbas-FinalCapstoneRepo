class Solution:
    def minOperations(self, word1, word2):
        n = len(word1)
        dp = [[0] * n for _ in range(n)]
        
        for i in range(n):
            dp[i][i] = 1 if word1[i] != word2[i] else 0
        
        for length in range(2, n+1):
            for i in range(n-length+1):
                j = i + length - 1
                dp[i][j] = min(dp[i+1][j-1] + (0 if word1[i] == word2[j] else 1),
                               dp[i+1][j] + 1,
                               dp[i][j-1] + 1)
                
                for k in range(i+1, j):
                    dp[i][j] = min(dp[i][j], dp[i][k] + dp[k+1][j])
        
        return dp[0][n-1]