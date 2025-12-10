class Solution:
    def maxScore(self, points, m: int):
        n = len(points)
        left, right = 0, sum(points)
        
        while left < right:
            mid = (left + right + 1) // 2
            count, curr_sum, max_min = 1, 0, float('inf')
            
            for i in range(n):
                curr_sum += points[i]
                if curr_sum >= mid:
                    count += 1
                    max_min = min(max_min, curr_sum)
                    curr_sum = 0
            
            if count > m:
                left = mid
            else:
                right = mid - 1
        
        return right