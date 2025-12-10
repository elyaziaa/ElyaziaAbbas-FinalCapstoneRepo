class Solution:
    def maximumWeight(self, intervals):
        intervals.sort(key=lambda x: (x[1], -x[0]))
        dp = [0] * (len(intervals) + 1)
        
        for i in range(1, len(intervals) + 1):
            dp[i] = max(dp[i - 1], intervals[i - 1][2])
            for j in range(i - 1, 0, -1):
                if intervals[i - 1][0] >= intervals[j - 1][1]:
                    dp[i] = max(dp[i], dp[j] + intervals[i - 1][2])
                    break
        
        result = []
        i = len(intervals)
        while i > 0:
            if dp[i] != dp[i - 1]:
                result.append(i - 1)
                i -= 2
            else:
                i -= 1
        
        return result[::-1][:4]