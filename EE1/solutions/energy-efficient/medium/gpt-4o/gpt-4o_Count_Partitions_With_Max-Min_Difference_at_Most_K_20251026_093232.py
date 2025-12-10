class Solution:
    def solve(self, nums, k):
        MOD = 10**9 + 7
        n = len(nums)
        
        # dp[i] will store the number of ways to partition nums[0:i+1]
        dp = [0] * (n + 1)
        dp[0] = 1  # Base case: one way to partition an empty array
        
        # Two pointers to maintain the window of valid partitions
        left = 0
        
        for right in range(n):
            # Maintain the window [left, right] such that max - min <= k
            while left <= right and (max(nums[left:right+1]) - min(nums[left:right+1])) > k:
                left += 1
            
            # The number of ways to partition nums[0:right+1] is the sum of ways
            # to partition nums[0:left], nums[0:left+1], ..., nums[0:right]
            dp[right + 1] = sum(dp[left:right+1]) % MOD
        
        return dp[n]
