class Solution:
    def subsequenceSumAfterCapping(self, nums, k):
        n = len(nums)
        answer = [False] * n
        
        for x in range(1, n + 1):
            capped = [min(num, x) for num in nums]
            dp = [False] * (k + 1)
            dp[0] = True
            
            for num in capped:
                for j in range(k, num - 1, -1):
                    if dp[j - num]:
                        dp[j] = True
            
            answer[x - 1] = dp[k]
        
        return answer