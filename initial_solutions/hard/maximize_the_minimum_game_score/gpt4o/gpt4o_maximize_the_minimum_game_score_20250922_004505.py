class Solution:
    def maxScore(self, points, m):
        def canAchieve(minScore):
            moves = 0
            for point in points:
                if point < minScore:
                    moves += minScore - point
                    if moves > m:
                        return False
            return True

        left, right = 0, max(points)
        while left < right:
            mid = (left + right + 1) // 2
            if canAchieve(mid):
                left = mid
            else:
                right = mid - 1
        return left