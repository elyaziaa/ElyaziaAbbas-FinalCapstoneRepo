class Solution:
    def minimumCost(self, nums, cost, k: int):
        n = len(nums)
        dp = [float('inf')] * n
        dp[0] = nums[0] * cost[0]
        
        for i in range(1, n):
            for j in range(i):
                dp[i] = min(dp[i], dp[j] + (sum(nums[j+1:i+1]) + k * (i-j)) * sum(cost[j+1:i+1]))
        
        return dp[-1]