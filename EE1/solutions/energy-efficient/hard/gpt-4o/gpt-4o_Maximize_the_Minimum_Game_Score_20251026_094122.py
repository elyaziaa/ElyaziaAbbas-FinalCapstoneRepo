
class Solution:
    def solve(self, points, m):
        def canAchieve(minScore):
            totalMoves = 0
            for point in points:
                if point < minScore:
                    totalMoves += minScore - point
                    if totalMoves > m:
                        return False
            return totalMoves <= m

        left, right = 0, max(points) + m
        while left < right:
            mid = (left + right + 1) // 2
            if canAchieve(mid):
                left = mid
            else:
                right = mid - 1
        return left
