class Solution:
    def maxDistance(self, side, points, k):
        def canPlaceWithMinDist(d):
            def dfs(idx, count):
                if count == k:
                    return True
                if idx == len(points):
                    return False
                for j in range(idx, len(points)):
                    if all(abs(points[j][0] - points[i][0]) + abs(points[j][1] - points[i][1]) >= d for i in selected):
                        selected.append(j)
                        if dfs(j + 1, count + 1):
                            return True
                        selected.pop()
                return False

            selected = []
            return dfs(0, 0)

        left, right = 0, 2 * side
        while left < right:
            mid = (left + right + 1) // 2
            if canPlaceWithMinDist(mid):
                left = mid
            else:
                right = mid - 1
        return left