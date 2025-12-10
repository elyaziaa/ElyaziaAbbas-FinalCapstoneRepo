class Solution:
    def solve(self, points, m):
        n = len(points)
        left, right = 0, max(points) * n
        
        while left < right:
            mid = (left + right) // 2
            moves = 0
            curr_sum = 0
            
            for i in range(n):
                if points[i] + curr_sum < mid:
                    moves += abs(mid - (points[i] + curr_sum))
                    curr_sum = mid
                else:
                    curr_sum = points[i]
            
            if moves > m:
                right = mid
            else:
                left = mid + 1
        
        return left - 1