class Solution:
    def solve(self, nums, k):
        n = len(nums)
        dp = [False] * (k + 1)
        dp[0] = True
        
        for num in nums:
            for i in range(k, num - 1, -1):
                dp[i] = dp[i] or dp[i - num]
        
        answer = []
        for x in range(1, n + 1):
            answer.append(dp[x])
        
        return answer