class Solution:
    def minXor(self, nums, k):
        def canPartition(maxXor):
            dp = [float('inf')] * (len(nums) + 1)
            dp[0] = 0
            for i in range(1, len(nums) + 1):
                xor = 0
                for j in range(i, 0, -1):
                    xor ^= nums[j - 1]
                    if xor <= maxXor:
                        dp[i] = min(dp[i], dp[j - 1] + 1)
            return dp[len(nums)] <= k

        left, right = 0, 0
        for num in nums:
            right ^= num

        while left < right:
            mid = (left + right) // 2
            if canPartition(mid):
                right = mid
            else:
                left = mid + 1

        return left