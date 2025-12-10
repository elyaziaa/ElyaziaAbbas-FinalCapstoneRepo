
class Solution:
    def solve(self, side, points, k):
        def canPlaceWithDistance(d):
            selected = []
            for x, y in points:
                if not selected:
                    selected.append((x, y))
                else:
                    if all(abs(x - sx) + abs(y - sy) >= d for sx, sy in selected):
                        selected.append((x, y))
                if len(selected) == k:
                    return True
            return False

        points.sort()
        low, high = 0, 2 * side
        best = 0

        while low <= high:
            mid = (low + high) // 2
            if canPlaceWithDistance(mid):
                best = mid
                low = mid + 1
            else:
                high = mid - 1

        return best
