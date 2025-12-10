class Solution:
    def maxTotalValue(self, nums, k: int):
        n = len(nums)
        prefix_max = [0] * (n + 1)
        prefix_min = [0] * (n + 1)
        for i in range(1, n + 1):
            prefix_max[i] = max(prefix_max[i - 1], nums[i - 1])
            prefix_min[i] = min(prefix_min[i - 1], nums[i - 1])
        
        dp = [[0] * (k + 1) for _ in range(n + 1)]
        for i in range(1, n + 1):
            for j in range(1, min(k, i) + 1):
                dp[i][j] = max(dp[x][j - 1] + max(prefix_max[i] - prefix_min[x], 0) for x in range(j - 1, i))
        
        return dp[n][k]