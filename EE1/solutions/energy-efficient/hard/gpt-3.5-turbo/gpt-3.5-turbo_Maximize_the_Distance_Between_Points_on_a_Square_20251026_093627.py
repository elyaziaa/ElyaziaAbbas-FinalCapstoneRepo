class Solution:
    def maxMinDist(self, side, points, k):
        def count_points(mid):
            count = 0
            i, j = side, 0
            for x, y in points:
                if abs(x - i) + abs(y - j) <= mid or abs(x - j) + abs(y - i) <= mid:
                    count += 1
            return count
        
        left, right = 0, side * 2
        while left < right:
            mid = (left + right) // 2
            if count_points(mid) < k:
                left = mid + 1
            else:
                right = mid
        
        return left

# Test cases
sol = Solution()
print(sol.maxMinDist(2, [[0,2],[2,0],[2,2],[0,0]], 4)) # Output: 2
print(sol.maxMinDist(2, [[0,0],[1,2],[2,0],[2,2],[2,1]], 4)) # Output: 1
print(sol.maxMinDist(2, [[0,0],[0,1],[0,2],[1,2],[2,0],[2,2],[2,1]], 5)) # Output: 1