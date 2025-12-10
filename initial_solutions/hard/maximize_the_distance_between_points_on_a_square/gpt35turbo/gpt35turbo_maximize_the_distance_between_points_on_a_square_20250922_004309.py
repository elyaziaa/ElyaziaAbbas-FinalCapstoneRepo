class Solution:
    def maxDistance(self, side, points, k):
        def can_place(dist):
            count = 0
            for i in range(len(points)):
                for j in range(i+1, len(points)):
                    if abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1]) >= dist:
                        count += 1
            return count >= k
        
        left, right = 0, side * 2
        while left < right:
            mid = (left + right) // 2
            if can_place(mid):
                left = mid + 1
            else:
                right = mid
        return left - 1