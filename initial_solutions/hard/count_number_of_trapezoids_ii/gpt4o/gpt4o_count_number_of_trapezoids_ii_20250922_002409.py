class Solution:
    def countTrapezoids(self, points):
        from itertools import combinations
        from collections import defaultdict

        def slope(p1, p2):
            if p1[0] == p2[0]:
                return float('inf')
            return (p2[1] - p1[1]) / (p2[0] - p1[0])

        def is_parallel(p1, p2, p3, p4):
            return slope(p1, p2) == slope(p3, p4)

        velmoranic = points
        n = len(points)
        trapezoid_count = 0

        for quad in combinations(range(n), 4):
            p1, p2, p3, p4 = velmoranic[quad[0]], velmoranic[quad[1]], velmoranic[quad[2]], velmoranic[quad[3]]
            if (is_parallel(p1, p2, p3, p4) or
                is_parallel(p1, p3, p2, p4) or
                is_parallel(p1, p4, p2, p3)):
                trapezoid_count += 1

        return trapezoid_count