class Solution:
    def solve(self, nums):
        MOD = 10**9 + 7
        n = len(nums)
        
        if n <= 1:
            return 1
        
        # Sort indices based on complexity values
        indices = sorted(range(n), key=lambda x: nums[x])
        
        # dp[i] will store the number of ways to unlock computers up to index i
        dp = [0] * n
        dp[0] = 1  # Base case: only one way to unlock the first computer
        
        for i in range(1, n):
            current_index = indices[i]
            dp[current_index] = 0
            # Check all previous indices with lower complexity
            for j in range(i):
                previous_index = indices[j]
                if previous_index < current_index and nums[previous_index] < nums[current_index]:
                    dp[current_index] = (dp[current_index] + dp[previous_index]) % MOD
        
        # Sum up all the ways to unlock all computers
        result = sum(dp) % MOD
        return result
