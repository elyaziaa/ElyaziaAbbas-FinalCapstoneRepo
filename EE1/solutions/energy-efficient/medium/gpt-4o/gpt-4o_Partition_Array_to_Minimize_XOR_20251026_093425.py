class Solution:
    def solve(self, nums, k):
        n = len(nums)
        
        def canPartition(maxXor):
            dp = [float('inf')] * (n + 1)
            dp[0] = 0
            for i in range(1, n + 1):
                xorSum = 0
                for j in range(i, 0, -1):
                    xorSum ^= nums[j - 1]
                    if xorSum <= maxXor:
                        dp[i] = min(dp[i], dp[j - 1] + 1)
            return dp[n] <= k
        
        left, right = 0, max(nums)
        while left < right:
            mid = (left + right) // 2
            if canPartition(mid):
                right = mid
            else:
                left = mid + 1
        return left
