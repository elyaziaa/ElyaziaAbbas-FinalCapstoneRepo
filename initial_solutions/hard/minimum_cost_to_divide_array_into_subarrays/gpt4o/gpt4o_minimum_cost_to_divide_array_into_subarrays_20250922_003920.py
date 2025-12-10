class Solution:
    def minimumCost(self, nums, cost, k):
        n = len(nums)
        prefix_sum_nums = [0] * (n + 1)
        prefix_sum_cost = [0] * (n + 1)
        
        for i in range(n):
            prefix_sum_nums[i + 1] = prefix_sum_nums[i] + nums[i]
            prefix_sum_cost[i + 1] = prefix_sum_cost[i] + cost[i]
        
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        
        for i in range(1, n + 1):
            for j in range(i):
                total_nums = prefix_sum_nums[i] + k * (i - j)
                total_cost = prefix_sum_cost[i] - prefix_sum_cost[j]
                dp[i] = min(dp[i], dp[j] + total_nums * total_cost)
        
        return dp[n]