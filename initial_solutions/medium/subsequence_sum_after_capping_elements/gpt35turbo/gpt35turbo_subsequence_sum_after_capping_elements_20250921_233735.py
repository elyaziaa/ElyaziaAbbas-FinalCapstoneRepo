class Solution:
    def subsequenceSumAfterCapping(self, nums, k: int):
        n = len(nums)
        answer = [False] * n
        
        for x in range(1, n+1):
            capped_nums = [min(num, x) for num in nums]
            dp = [False] * (k+1)
            dp[0] = True
            
            for num in capped_nums:
                for i in range(k, num-1, -1):
                    dp[i] |= dp[i - num]
            
            answer[x-1] = dp[k]
        
        return answer