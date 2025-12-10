class Solution:
    def minTime(self, skill, mana):
        n = len(skill)
        m = len(mana)
        
        dp = [0] * (m + 1)
        
        for i in range(1, n + 1):
            new_dp = [0] * (m + 1)
            for j in range(1, m + 1):
                new_dp[j] = max(dp[j], new_dp[j - 1]) + skill[i - 1] * mana[j - 1]
            dp = new_dp
        
        return dp[m]