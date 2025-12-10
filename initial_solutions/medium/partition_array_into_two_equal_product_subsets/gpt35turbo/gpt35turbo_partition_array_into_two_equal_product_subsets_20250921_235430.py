class Solution:
    def checkEqualPartitions(self, nums, target: int):
        n = len(nums)
        total_sum = sum(nums)
        
        if total_sum % target != 0:
            return False
        
        subset_sum = total_sum // target
        
        dp = [False] * (1 << n)
        dp[0] = True
        
        for mask in range(1 << n):
            if not dp[mask]:
                continue
            
            for i in range(n):
                if not (mask & (1 << i)):
                    new_mask = mask | (1 << i)
                    if nums[i] <= subset_sum - (mask % subset_sum):
                        dp[new_mask] = True
                    else:
                        break
        
        return dp[(1 << n) - 1]