class Solution:
    def solve(self, intervals):
        intervals.sort(key=lambda x: (x[1], x[0]))
        n = len(intervals)
        
        def find_next_non_overlapping(index):
            lo, hi = index + 1, n
            while lo < hi:
                mid = (lo + hi) // 2
                if intervals[mid][0] > intervals[index][1]:
                    hi = mid
                else:
                    lo = mid + 1
            return lo
        
        dp = [[0, []] for _ in range(n + 1)]
        
        for i in range(n - 1, -1, -1):
            next_index = find_next_non_overlapping(i)
            if dp[i + 1][0] > intervals[i][2] + dp[next_index][0]:
                dp[i] = dp[i + 1]
            else:
                dp[i] = [intervals[i][2] + dp[next_index][0], [i] + dp[next_index][1]]
        
        max_score = 0
        best_indices = []
        
        for i in range(n):
            if len(dp[i][1]) <= 4 and dp[i][0] > max_score:
                max_score = dp[i][0]
                best_indices = dp[i][1]
        
        return best_indices[:4]
