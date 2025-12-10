class Solution:
    def countPartitions(self, nums, k):
        MOD = 10**9 + 7
        n = len(nums)
        dp = [0] * (n + 1)
        dp[0] = 1
        
        for i in range(1, n + 1):
            max_val = min_val = nums[i - 1]
            for j in range(i, 0, -1):
                max_val = max(max_val, nums[j - 1])
                min_val = min(min_val, nums[j - 1])
                if max_val - min_val <= k:
                    dp[i] = (dp[i] + dp[j - 1]) % MOD
                else:
                    break
        
        return dp[n]