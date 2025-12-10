class Solution:
    def solve(self, intervals):
        intervals.sort(key=lambda x: (x[1], -x[0], -x[2]))
        dp = [0] * (len(intervals) + 1)
        prev = [0] * (len(intervals) + 1)
        
        for i in range(1, len(intervals) + 1):
            dp[i] = dp[i - 1]
            prev[i] = prev[i - 1]
            for j in range(i - 1, -1, -1):
                if intervals[i - 1][0] > intervals[j][1]:
                    if dp[i] < dp[j] + intervals[i - 1][2]:
                        dp[i] = dp[j] + intervals[i - 1][2]
                        prev[i] = j
        
        res = []
        idx = len(intervals)
        while idx > 0:
            if dp[idx] > dp[idx - 1]:
                res.append(idx - 1)
                idx = prev[idx]
            else:
                idx -= 1
        
        return sorted(res)