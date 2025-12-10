class Solution:
    def totalBeauty(self, nums):
        MOD = 10**9 + 7
        max_num = max(nums)
        n = len(nums)
        
        # dp[g] will store the number of strictly increasing subsequences with GCD exactly g
        dp = [0] * (max_num + 1)
        
        # Iterate over each number in nums
        for num in nums:
            # We need to update dp[g] for all g that are divisors of num
            # We use a temporary array to avoid overwriting dp values in the same iteration
            new_dp = dp[:]
            for g in range(1, num + 1):
                if num % g == 0:
                    # Count subsequences ending with 'num' having GCD exactly 'g'
                    # We can extend all subsequences with GCD exactly 'g' to include 'num'
                    new_dp[g] = (new_dp[g] + dp[g]) % MOD
            # Every single number is a subsequence with GCD equal to itself
            new_dp[num] = (new_dp[num] + 1) % MOD
            dp = new_dp
        
        # Calculate the total beauty
        total_beauty = 0
        for g in range(1, max_num + 1):
            total_beauty = (total_beauty + g * dp[g]) % MOD
        
        return total_beauty